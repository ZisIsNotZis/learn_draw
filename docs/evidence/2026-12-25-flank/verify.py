"""Audit both comparison panes and isolate the side crease."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops
root = Path(sys.argv[1])
p = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
ref = Image.open("image.jpg").convert("RGB")
images,paths={},{}
for v in ("bankfront","sidebend","sidepull"):
    x = root/(v+"24")
    frame = Image.open(x/"check1/draft-fullres.png").convert("RGB")
    images[v] = frame
    for name,scale,box in [('bodice',1,(400,370,1000,830)),('flank',3,(690,512,890,740))]:
        pair = Image.open(x/(name+'.png')).convert("RGB")
        w,h = ref.crop(box).size
        w,h = w*scale,h*scale
        assert pair.size==(2*w+4,h+28)
        for offset,src in ((0,ref),(w+4,frame)):
            block = src.crop(box).resize((w,h),Image.Resampling.NEAREST)
            assert block.tobytes()==pair.crop((offset,28,offset+w,28+h)).tobytes(), (v,name,offset)
    paths[v] = {node.attrib["id"]:node.attrib for node in ET.parse(x/p/'artwork.svg').iter()
                if node.tag.endswith(('path','rect'))}
for a,b in (("bankfront","sidebend"),("sidebend","sidepull")):
    changes={k for k in paths[a].keys()|paths[b].keys() if paths[a].get(k)!=paths[b].get(k)}
    print(a,b,ImageChops.difference(images[a],images[b]).getbbox(),sorted(changes))
    if a == "bankfront":
        assert changes == {"A-blouse-side-right-0", "fill-A-bodice-upper"}
    if a=="sidebend":
        assert changes=={"A-blouse-flank-0"}
        for name in changes:
            assert name not in paths[a] and paths[b][name]["data-class"]=="fold_edge"
