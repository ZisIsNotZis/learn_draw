"""Audit comparison panes and the two marks on the outer panels."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops
root = Path(sys.argv[1])
p = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
ref = Image.open("image.jpg").convert("RGB")
images,paths={},{}
for v in ("glintseat","bankfront","dartfront"):
    x = root/(v+"24")
    frame = Image.open(x/"check1/draft-fullres.png").convert("RGB")
    images[v] = frame
    for name,scale,box in [('bodice',1,(400,370,1000,830)),('seam',3,(566,545,786,735))]:
        pair = Image.open(x/(name+'.png')).convert("RGB")
        w,h = ref.crop(box).size
        w,h = w*scale,h*scale
        assert pair.size==(2*w+4,h+28)
        for offset,src in ((0,ref),(w+4,frame)):
            block = src.crop(box).resize((w,h),Image.Resampling.NEAREST)
            assert block.tobytes()==pair.crop((offset,28,offset+w,28+h)).tobytes(), (v,name,offset)
    paths[v] = {node.attrib["id"]:node.attrib for node in ET.parse(x/p/'artwork.svg').iter()
                if node.tag.endswith(('path','rect'))}
for a,b in (("glintseat","bankfront"),("bankfront","dartfront")):
    changes={k for k in paths[a].keys()|paths[b].keys() if paths[a].get(k)!=paths[b].get(k)}
    print(a,b,ImageChops.difference(images[a],images[b]).getbbox(),sorted(changes))
    if a=="bankfront":
        assert changes=={"A-blouse-fall-"+s+"-gather-0" for s in ("near","far")}
        for name in changes:
            assert name not in paths[a] and paths[b][name]["data-class"]=="fold_edge"
# Check the lit gap by the near arm separately from garment geometry.
samples=[(x,y) for x in (780,800,820,840) for y in (650,675,700,725,750)]
for point in samples:
    assert len({im.getpixel(point) for im in images.values()})==1
    print(point,ref.getpixel(point),images["dartfront"].getpixel(point))
