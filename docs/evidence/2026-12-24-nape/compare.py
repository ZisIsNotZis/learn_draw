"""Check crop identity and the two collar leaves after hidden surface removal."""
from pathlib import Path
import sys
import re
from xml.etree import ElementTree as ET
from PIL import Image


def area(path):
    assert not set(re.findall("[a-zA-Z]",path))-set("MLZ")
    total=0
    for segment in path.split("M")[1:]:
        pts=[(float(x),float(y)) for x,y in re.findall(r"([-\d.]+),([-\d.]+)",segment)]
        total+=sum(x*v-y*u for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]))
    return abs(total)/2


def inspect(file):
    root=file.parents[4]
    pair=Image.open(root/"collar.png").convert("RGB")
    assert pair.size==(1124,528)
    for x,src in ((0,"image.jpg"),(564,root/"check1/draft-fullres.png")):
        crop=Image.open(src).convert("RGB").crop((460,240,1020,740))
        assert pair.crop((x,28,x+560,528)).tobytes()==crop.tobytes()
    doc={el.get("id"):el.get("d") for el in ET.parse(file).iter() if el.get("d")}
    leaves=[doc["fill-A-collar-"+side] for side in ("left","right")]
    print(root.name,[round(area(d)) for d in leaves])
    return leaves,doc["fill-A-neck"],{k:v for k,v in doc.items() if k and k.startswith("fill-A-bow")}


if __name__=="__main__":
    base,nape,yoke=map(inspect,map(Path,sys.argv[1:]))
    assert nape==yoke and nape[2] and all(a!=b for a,b in zip(base,nape))
