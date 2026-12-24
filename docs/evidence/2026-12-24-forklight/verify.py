"""Verify native comparison panes, fixed artwork and independently toggled fields."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image,ImageChops

root=Path(sys.argv[1])
study=".scratch/35-r1-articulated-study/evidence/A-full-figure-v2"
teacher=Image.open("image.jpg").convert("RGB")
base=None
fields={}
pictures={}
for v in "pinroll bluecrest rosebank crestbank".split():
    folder=root/(v+"24")
    pair=Image.open(folder/"fork.png").convert("RGB")
    picture=Image.open(folder/"check1/draft-fullres.png").convert("RGB")
    pictures[v]=picture
    for x,im in ((0,teacher),(524,picture)):
        assert im.crop((120,580,640,1024)).tobytes()==pair.crop((x,28,x+520,472)).tobytes()
    svg=ET.parse(folder/study/"artwork.svg").getroot()
    fields[v]={}
    for node in list(svg):
        key=node.get("id","")
        if not key and len(node)==1:
            key=node[0].get("id","")
        if key.removesuffix("-spectrum") in ("A-rose-stream","A-ice-crest"):
            fields[v][key]=ET.tostring(node)
            svg.remove(node)
    fixed=ET.canonicalize(ET.tostring(svg),strip_text=True)
    if base is None:
        base=fixed
    assert fixed==base
for suffix in ("","-spectrum"):
    rose="A-rose-stream"+suffix
    ice="A-ice-crest"+suffix
    assert fields["pinroll"][rose]==fields["bluecrest"][rose]
    assert fields["rosebank"][rose]==fields["crestbank"][rose]
    assert fields["bluecrest"][ice]==fields["crestbank"][ice]
    assert ice not in fields["pinroll"] and ice not in fields["rosebank"]
assert fields["pinroll"]["A-rose-stream"]!=fields["rosebank"]["A-rose-stream"]
for a,b in (("pinroll","bluecrest"),("rosebank","crestbank")):
    box=ImageChops.difference(pictures[a],pictures[b]).getbbox()
    print(a,b,box)
    assert box and box[0]>=395 and box[1]>=630 and box[2]<=558 and box[3]<=786
for name,im in [("teacher",teacher),*pictures.items()]:
    print(name,[im.getpixel(p) for p in [(490,670),(460,710),(372,690),(265,819),(290,876)]])
    print("amber exit",name,[im.getpixel((x,985)) for x in range(400,561,20)])
    print("sweep",name,im.getpixel((430,730)))
for v in ("pinroll","bluecrest"):
    pair=Image.open(root/(v+"24")/"detail.png").convert("RGB")
    for x,im in ((0,teacher),(784,pictures[v])):
        enlarged=im.crop((190,610,580,830)).resize((780,440),Image.Resampling.NEAREST)
        assert enlarged.tobytes()==pair.crop((x,28,x+780,468)).tobytes()
