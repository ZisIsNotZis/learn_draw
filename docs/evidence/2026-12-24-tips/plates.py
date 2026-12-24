"""Check both sides of each review crop and the limits of the colour change."""
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image,ImageChops
import sys

base,notch,sweep,elbow,shade=map(Path,sys.argv[1:])


def draft(root):
    return Image.open(root/"check1/draft-fullres.png").convert("RGB")


def compare(folder,name,box):
    x,y,w,h=box
    pair=Image.open(folder/name).convert("RGB")
    assert pair.size==(2*w+4,h+28)
    for offset,source in ((0,Image.open("image.jpg").convert("RGB")),(w+4,draft(folder))):
        assert pair.crop((offset,28,offset+w,28+h)).tobytes()==source.crop((x,y,x+w,y+h)).tobytes()


for root in (base,notch):
    compare(root,"bow.png",(350,355,540,380))
for root in (notch,sweep,elbow,shade):
    compare(root,"arm.png",(660,268,364,710))


def paths(root):
    file,=root.glob(".scratch/*/evidence/*/artwork.svg")
    return {e.get("id"):e.attrib for e in ET.parse(file).iter() if e.get("d")}


a,b=paths(elbow),paths(shade)
edits={k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}
print("shade",sorted(edits))
assert edits and all(k.startswith("fill-A-arm") for k in edits)
for before,after in ((base,notch),(notch,sweep),(sweep,elbow),(elbow,shade)):
    print(after.name,ImageChops.difference(draft(before),draft(after)).getbbox())
