"""Verify the factorial control and the source of both halves of each plate."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from PIL import Image,ImageChops

gaze = sys.argv[1]=="--gaze"
folders = list(map(Path,sys.argv[2:] if gaze else sys.argv[1:]))
p = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
def load(root):
    frame = Image.open(root/'check1/draft-fullres.png').convert('RGB')
    ref = Image.open('image.jpg').convert('RGB')
    for name,scale in [('head',1),('detail',2)]:
        plate = Image.open(root/(name+'.png')).convert('RGB')
        w,h = 360*scale,330*scale
        assert plate.size == (2*w+4,h+28)
        for x,src in ((0,ref),(w+4,frame)):
            sample = src.crop((520,100,880,430)).resize((w,h),Image.Resampling.NEAREST)
            assert sample.tobytes()==plate.crop((x,28,x+w,28+h)).tobytes()
    tree = ET.parse(root/p/'artwork.svg')
    paths = {e.attrib['id']:e.attrib for e in tree.iter() if e.tag.endswith(('path','rect'))}
    shade = tree.find(".//*[@id='wash-brow']")
    return frame,paths,ET.tostring(shade) if shade is not None else None

data = list(map(load,folders))
for i,j in (((0,1),(1,2),(2,3)) if gaze else ((0,1),(2,3),(0,2),(1,3))):
    a,b = data[i],data[j]
    keys = {k for k in a[1].keys()|b[1].keys() if a[1].get(k)!=b[1].get(k)}
    box = ImageChops.difference(a[0],b[0]).getbbox()
    print(i,j,box,sorted(keys))
    if gaze and j == 3:
        assert a[1]["fill-A-face"] != b[1]["fill-A-face"]
        continue
    assert box and box[0]>=520 and box[2]<=880 and box[1]>=100 and box[3]<=430
    if gaze:
        assert all(k.startswith(("fill-A-iris-", "fill-A-pupil-", "fill-A-glint-", "fill-A-eye-")) and k.endswith("-right") for k in keys if k != "fill-A-face")
        assert a[2]==b[2]
    elif j-i==2:
        assert keys=={'fill-A-face'}
        assert not a[2] and b[2]
        assert {**a[1]['fill-A-face'],'fill':'url(#wash-brow)'} == b[1]['fill-A-face']
    else:
        assert a[2]==b[2]
        assert not any(k.startswith(('fill-A-eye-','fill-A-iris-','fill-A-lash-',
                                     'fill-A-glint-','fill-A-pupil-')) for k in keys if k != "fill-A-face")
