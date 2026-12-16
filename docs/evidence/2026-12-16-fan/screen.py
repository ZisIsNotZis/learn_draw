"""Check camera-plane independence, gradient mixing and transmission of ink."""
from itertools import combinations
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET
from PIL import Image
import sys
import math
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import edges,crosses,inside

rays=f.build()["lights"]
assert len(rays)==3
rings=[]
for ray in rays:
    ring=[f.full(*p) for p in ray["rim"]]
    assert not any(crosses(a,b) for a,b in combinations(edges(ring),2))
    rings.append(ring)
with patch.dict(f.LAYOUT,lap_supports=tuple((x+18,y+9) for x,y in f.LAYOUT["lap_supports"])):
    assert f.build()["lights"]==rays
print("simple rims, independent of pose")
if len(sys.argv)==1:
    raise SystemExit

old,new,plain,lit=map(Path,sys.argv[1:])
assert new.read_bytes().split(b"<!-- A-rose-amber-light:")[0]+b"</svg>\n"==old.read_bytes()
base,out=(Image.open(p).convert("RGB") for p in (plain,lit))
assert base.crop((0,0,1024,600)).tobytes()==out.crop((0,0,1024,600)).tobytes()


def sources(x,y):
    return tuple(i for i,ring in enumerate(rings) if inside(ring,f.full(x+.5,y+.5)))


def probe(x,y):
    color=base.getpixel((x,y))
    for k in sources(x,y):
        ray=rays[k]
        (a,b),(c,d)=ray["axis"]
        t=((x+.5-a)*(c-a)+(y+.5-b)*(d-b))/((c-a)**2+(d-b)**2)
        for (p,start),(q,end) in zip(ray["stops"],ray["stops"][1:]):
            if p<=t<=q:
                frac=(t-p)/(q-p)
                dye=[i+(j-i)*frac for i,j in zip(bytes.fromhex(start[1:]),bytes.fromhex(end[1:]))]
                color=tuple(255-(255-u)*(255-v)/255 for u,v in zip(color,dye))
                break
        else:
            raise AssertionError(t)
    actual=out.getpixel((x,y))
    assert max(abs(i-j) for i,j in zip(color,actual))<=2,(x,y,color,actual)
    return actual


# Interior midpoints of opposite banks avoid antialiasing at the silhouette.
for i,ray in enumerate(rays):
    for j in (2,6,9):
        x,y=[int((a+b)/2) for a,b in zip(ray["rim"][j],ray["rim"][-1-j])]
        if 0<x<1024 and 0<y<1024:
            assert i in sources(x,y)
            print(x,y,sources(x,y),base.getpixel((x,y)),probe(x,y))

# Select an interior point of a vertical or diagonal crease and a neighbour
# three columns to the right, both away from all light boundaries.
for node in ET.parse(old).iter():
    if not node.get("id","").startswith(("A-skirt-valley-","A-skirt-lip-")):
        continue
    pts=[tuple(map(float,t.split(","))) for t in node.get("d").split() if "," in t]
    pairs=[]
    for x,y in pts[4:-4]:
        a,b=int(x),int(y)
        if sources(a,b) and all(sources(a+u,b+v)==sources(a,b)
                                for u in (-2,0,5) for v in (-2,0,2)):
            pairs.append((a,b))
    if pairs:
        x,y=pairs[len(pairs)//2]
        print(node.get("id"),len(pairs),(x,y),base.getpixel((x,y)),base.getpixel((x+3,y)),probe(x,y),probe(x+3,y))
    else:
        print(node.get("id"),"no interior pair")

# Check the entire bounding box, including the space around the curved belt.
belt=next(e for e in ET.parse(old).iter() if e.get("data-part")=="A-waist-band")
xx,yy=zip(*(map(float,t.split(",")) for t in belt.get("d").split() if "," in t))
box=(math.floor(min(xx)),math.floor(min(yy)),math.ceil(max(xx)),math.ceil(max(yy)))
print("belt",box)
assert base.crop(box).tobytes()==out.crop(box).tobytes()
