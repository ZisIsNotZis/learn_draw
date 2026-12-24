"""Audit both comparison panes and isolate the pleat changes."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops
root = Path(sys.argv[1])
p = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
ref = Image.open("image.jpg").convert("RGB")
images,paths={},{}
variants=sys.argv[2:] or ("bankfront","lappleat","lapink","openloop","rollloop")
for v in variants:
    x = root/(v+"24")
    frame = Image.open(x/"check1/draft-fullres.png").convert("RGB")
    images[v] = frame
    for name,scale,box in [("02",2,(200,748,640,1024))]:
        pair = Image.open(x/(name+'.png')).convert("RGB")
        w,h = ref.crop(box).size
        w,h = w*scale,h*scale
        assert pair.size==(2*w+4,h+28)
        for offset,src in ((0,ref),(w+4,frame)):
            block = src.crop(box).resize((w,h),Image.Resampling.NEAREST)
            assert block.tobytes()==pair.crop((offset,28,offset+w,28+h)).tobytes(), (v,name,offset)
    paths[v] = {node.attrib["id"]:node.attrib for node in ET.parse(x/p/'artwork.svg').iter()
                if node.tag.endswith(('path','rect'))}
pairs=zip(variants,variants[1:]) if sys.argv[2:] else (
    ("bankfront","lappleat"),("lappleat","lapink"),("lappleat","openloop"),("openloop","rollloop"))
for a,b in pairs:
    changes={k for k in paths[a].keys()|paths[b].keys() if paths[a].get(k)!=paths[b].get(k)}
    print(a,b,ImageChops.difference(images[a],images[b]).getbbox(),sorted(changes))
    if a=="bankfront":
        assert changes=={"A-skirt-ridge-0","A-skirt-valley-knee-0","A-skirt-valley-knee-1"}
    elif b=="lapink":
        assert changes=={"A-skirt-knee-lip-0"}
        assert paths[b]["A-skirt-knee-lip-0"]["data-class"]=="fold_edge"

    else:
        assert all(k.startswith(("fill-A-underskirt","fill-A-fold-cream","fill-A-skirt-", "A-skirt-")) for k in changes)
        assert "fill-A-underskirt-tone-a8c4d4" in changes

# Keep the cool reverse distinct from the mint front, including holes.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-long-skirt"))
from areas import clip
def area(node,box=((0,480,641),(1,875,946))):
    total=0
    for ring in node["d"].split("Z"):
        poly=[tuple(map(float,t.split(","))) for t in ring.split() if "," in t]
        for axis,lo,hi in box:
            poly=clip(clip(poly,axis,lo,1),axis,hi,-1)
        total+=sum(x*v-y*u for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1]))/2
    return abs(total)
for v,frame in paths.items():
    print(v,"reverse,front",*[round(area(frame["fill-A-underskirt-tone-"+dye]),1)
                              for dye in ("a8c4d4","cbdfd3")])
    print("train",round(area(frame["fill-A-skirt-teal"],((0,0,1024),(1,0,1024))),1))
