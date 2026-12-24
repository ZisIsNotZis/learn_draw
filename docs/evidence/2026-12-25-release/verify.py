"""Audit the two frame crops and identify the affected visible surfaces."""
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image,ImageChops
import sys

p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
target=Image.open("image.jpg").convert("RGB")
def read(folder):
    svg=ET.parse(folder/p/"artwork.svg")
    data={n.get('id'):n.attrib for n in svg.iter() if n.get('id')}
    png=folder/"check1/draft-fullres.png"
    frame=Image.open(png).convert("RGB")
    plate=Image.open(folder/"03.png").convert("RGB")
    assert plate.size==(2052,668)
    for start,src in ((0,target),(1028,frame)):
        crop=src.crop((0,704,512,1024)).resize((1024,640),Image.Resampling.NEAREST)
        assert crop.tobytes()==plate.crop((start,28,start+1024,668)).tobytes()
    print(folder.name,sha256(png.read_bytes()).hexdigest())
    return data,frame

a,before=read(Path(sys.argv[1]))
b,after=read(Path(sys.argv[2]))
changes={k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}
print(sorted(changes),ImageChops.difference(before,after).getbbox())
assert changes and all(k.startswith(("fill-A-skirt","fill-A-underskirt","fill-A-fold-cream","A-skirt-")) for k in changes)
