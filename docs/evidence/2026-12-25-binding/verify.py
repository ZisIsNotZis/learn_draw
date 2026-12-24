"""Audit both comparison panes and isolate the binding changes."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops
root = Path(sys.argv[1])
p = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
ref = Image.open("image.jpg").convert("RGB")
images,paths={},{}
for v in ("plumbarm","deepreturn","freehang"):
    x = root/(v+"24")
    frame = Image.open(x/"check1/draft-fullres.png").convert("RGB")
    images[v] = frame
    for name,scale,box in [('bracing',1,(560,400,1024,1000)),('binding',3,(730,425,1020,740))]:
        pair = Image.open(x/(name+'.png')).convert("RGB")
        w,h = ref.crop(box).size
        w,h = w*scale,h*scale
        assert pair.size==(2*w+4,h+28)
        for offset,src in ((0,ref),(w+4,frame)):
            block = src.crop(box).resize((w,h),Image.Resampling.NEAREST)
            assert block.tobytes()==pair.crop((offset,28,offset+w,28+h)).tobytes(), (v,name,offset)
    paths[v] = {node.attrib["id"]:node.attrib for node in ET.parse(x/p/'artwork.svg').iter()
                if node.tag.endswith(('path','rect'))}
for a,b in (("plumbarm","deepreturn"),("plumbarm","freehang")):
    changes={k for k in paths[a].keys()|paths[b].keys() if paths[a].get(k)!=paths[b].get(k)}
    print(a,b,ImageChops.difference(images[a],images[b]).getbbox(),sorted(changes))
    if b=="deepreturn":
        assert changes == {"fill-A-cuff-lining",*(f"A-cuff-far-rim-{i}" for i in range(3))}
    else:
        assert {"fill-A-arm-tone-d6aec2","fill-A-right-cuff","fill-A-hair-underlock"} <= changes
    for version in (a,b):
        for name in ("fill-A-arm-tone-d6aec2","fill-A-arm-tone-f2e3d3","fill-A-cuff-lining"):
            rings=paths[version][name]["d"].split("Z")
            area=0
            for ring in rings:
                poly=[tuple(map(float,t.split(","))) for t in ring.split() if "," in t]
                area+=sum(x*v-y*u for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1]))/2
            print(version,name,round(abs(area),1))
