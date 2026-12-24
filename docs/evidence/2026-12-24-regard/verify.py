"""Audit comparison panes and the two isolated pupil changes."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops
root = Path(sys.argv[1])
p = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
ref = Image.open("image.jpg").convert("RGB")
images,paths={},{}
for v in ("saddleroll","jawturn","lowpupil","templerise","templegaze"):
    x = root/(v+"24")
    frame = Image.open(x/"check1/draft-fullres.png").convert("RGB")
    images[v] = frame
    for name,scale,box in [('u',1,(460,0,960,510)),('e',3,(590,210,810,332))]:
        pair = Image.open(x/(name+'.png')).convert("RGB")
        w,h = ref.crop(box).size
        w,h = w*scale,h*scale
        assert pair.size==(2*w+4,h+28)
        for offset,src in ((0,ref),(w+4,frame)):
            block = src.crop(box).resize((w,h),Image.Resampling.NEAREST)
            assert block.tobytes()==pair.crop((offset,28,offset+w,28+h)).tobytes(), (v,name,offset)
    paths[v] = {node.attrib["id"]:node.attrib for node in ET.parse(x/p/'artwork.svg').iter()
                if node.tag.endswith(('path','rect'))}
for a,b in (("saddleroll","jawturn"),("jawturn","lowpupil"),("templerise","templegaze")):
    keys={k for k in paths[a].keys()|paths[b].keys() if paths[a].get(k)!=paths[b].get(k)}
    print(a,b,ImageChops.difference(images[a],images[b]).getbbox(),sorted(keys))
    if a=="saddleroll":
        assert not any(k.startswith(("fill-A-iris","fill-A-pupil","fill-A-glint","fill-A-eye","fill-A-lash")) for k in keys)
    else:
        assert all(k.startswith(("fill-A-iris","fill-A-pupil")) for k in keys)
