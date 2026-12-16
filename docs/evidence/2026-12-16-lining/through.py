"""Predict transmitted colours on both sides of crossing marks and within the ink."""
from itertools import combinations
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET
from PIL import Image
import sys
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import inside,crosses,edges

lights=f.build()["lights"]
assert len(lights)==2
rings=[[f.full(*p) for p in ray["rim"]] for ray in lights]
for ring in rings:
    assert not any(crosses(a,b) for a,b in combinations(edges(ring),2))
with patch.dict(f.LAYOUT,lap_supports=tuple((x-20,y+10) for x,y in f.LAYOUT["lap_supports"])):
    assert f.build()["lights"]==lights
old,new,plain,lit=map(Path,sys.argv[1:])
assert new.read_bytes().split(b"<!-- A-rose-stream:")[0]+b"</svg>\n"==old.read_bytes()
a,b=(Image.open(p).convert("RGB") for p in (plain,lit))
assert a.crop((0,0,1024,600)).tobytes()==b.crop((0,0,1024,600)).tobytes()

def covers(x,y):
    return [i for i,ring in enumerate(rings) if inside(ring,f.full(x+.5,y+.5))]


def verify(x,y):
    old=a.getpixel((x,y))
    expected=old
    for i in covers(x,y):
        ray=lights[i]
        (u,v),(p,q)=ray["axis"]
        t=((x+.5-u)*(p-u)+(y+.5-v)*(q-v))/((p-u)**2+(q-v)**2)
        t=min(1,max(0,t))
        for (lo,start),(hi,end) in zip(ray["stops"],ray["stops"][1:]):
            if lo<=t<=hi:
                dye=[i+(j-i)*(t-lo)/(hi-lo) for i,j in zip(bytes.fromhex(start[1:]),bytes.fromhex(end[1:]))]
                expected=tuple(255-(255-i)*(255-j)/255 for i,j in zip(expected,dye))
                break
    actual=b.getpixel((x,y))
    assert max(abs(i-j) for i,j in zip(expected,actual))<=2,(x,y,expected,actual)
    return old,actual


# Use the middle eligible sample, independent of colour. Test the normal
# on both sides of the actual exported mark, away from light boundaries.
for e in ET.parse(old).iter():
    name=e.get("id","")
    if not name.startswith(("A-skirt-ridge-","A-skirt-hem-trim-","A-skirt-far-edge-","A-skirt-valley-")):
        continue
    pts=[tuple(map(float,t.split(","))) for t in e.get("d").split() if "," in t]
    offsets=8 if "trim" in name else 3
    samples=[]
    for j,(x,y) in enumerate(pts[1:-1],1):
        x,y=int(x),int(y)
        if not (10<x<1014 and 10<y<1014 and covers(x,y)):
            continue
        u,v=pts[j-1]
        p,q=pts[j+1]
        dx,dy=(0,offsets) if abs(p-u)>abs(q-v) else (offsets,0)
        triplet=[(x+k*dx,y+k*dy) for k in (-1,0,1)]
        if all(covers(i+h,j+w)==[0] for i,j in triplet for h,w in ((-2,0),(2,0),(0,-2),(0,2))):
            samples.append(triplet)
    if samples:
        tri=samples[len(samples)//2]
        print(name,tri[1],[verify(*xy) for xy in tri])
    else:
        print(name,"no interior triplet")
for x,y in ((300,725),(900,805),(960,930)):
    print(x,y,covers(x,y),verify(x,y))
