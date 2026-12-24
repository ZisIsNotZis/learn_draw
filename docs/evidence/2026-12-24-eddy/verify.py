"""Check both native panes, field ordering and all unaffected SVG nodes."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image

root=Path(sys.argv[1])
study=".scratch/35-r1-articulated-study/evidence/A-full-figure-v2"
teacher=Image.open("image.jpg").convert("RGB")
base=None
banks={}
tips={}
for v in "bluecrest foamtip tideline foamtide sprayroot tideroot".split():
    folder=root/(v+"24")
    pair=Image.open(folder/"spray.png").convert("RGB")
    picture=Image.open(folder/"check1/draft-fullres.png").convert("RGB")
    for x,im in ((0,teacher),(604,picture)):
        assert im.crop((0,460,600,870)).tobytes()==pair.crop((x,28,x+600,438)).tobytes()
    svg=ET.parse(folder/study/"artwork.svg").getroot()
    order=[]
    for node in list(svg):
        key=node.get("id","")
        if key.startswith("A-field-"):
            order.append(key[8:])
        if key in ("A-field-spray","A-field-spur","A-field-bank"):
            if key=="A-field-bank":
                banks[v]=node.attrib
            else:
                tips.setdefault(v,[]).append(node.attrib)
            svg.remove(node)
    assert order==["swell","eddy"]+([] if v in ("bluecrest","tideline") else ["spray","spur"])+["bank"]
    fixed=ET.canonicalize(ET.tostring(svg),strip_text=True)
    if base is None:
        base=fixed
    assert fixed==base
assert tips["foamtip"]==tips["foamtide"]!=tips["tideroot"]==tips["sprayroot"]
assert banks["bluecrest"]==banks["foamtip"]==banks["sprayroot"]
assert banks["tideline"]==banks["foamtide"]==banks["tideroot"]!=banks["bluecrest"]
# Reference samples at the pale garment rim. A low channel is a cue
# to inspect an edge, not automatic ownership of a given material.
for x in (430,480,520):
    hits=[(y,teacher.getpixel((x,y))) for y in range(768,791)
          if min(teacher.getpixel((x,y)))<110]
    print(x,hits[:2])
