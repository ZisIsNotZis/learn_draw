"""Verify plate sources and what moved in the exported illustration."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from PIL import Image,ImageChops
p = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
def load(root):
    frame=Image.open(root/'check1/draft-fullres.png').convert('RGB')
    ref=Image.open('image.jpg').convert('RGB')
    for name,scale,box in [('head',1,(520,100,880,430)),('eye',3,(590,210,810,332))]:
        plate=Image.open(root/(name+'.png')).convert('RGB')
        w,h=ref.crop(box).size
        w,h=w*scale,h*scale
        assert plate.size==(2*w+4,h+28)
        for x,src in ((0,ref),(w+4,frame)):
            sample=src.crop(box).resize((w,h),Image.Resampling.NEAREST)
            assert sample.tobytes()==plate.crop((x,28,x+w,28+h)).tobytes()
    paths={e.attrib['id']:e.attrib for e in ET.parse(root/p/'artwork.svg').iter()
           if e.tag.endswith(('path','rect'))}
    return frame,paths

base,old=load(Path(sys.argv[1]))
for path in sys.argv[2:]:
    test,new=load(Path(path))
    keys={k for k in old.keys()|new.keys() if old.get(k)!=new.get(k)}
    box=ImageChops.difference(base,test).getbbox()
    print(path,box,sorted(keys))
    assert box and box[0]>=520 and box[2]<=880 and box[1]>=100 and box[3]<=430
    if "fill-A-hair-brow-fan" not in new:
        assert box[0]>=590 and box[2]<=810 and box[1]>=210 and box[3]<=332
    assert not any(k.startswith(('fill-A-pupil-','fill-A-glint-')) for k in keys)
