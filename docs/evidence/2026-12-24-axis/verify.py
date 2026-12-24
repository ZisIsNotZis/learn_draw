"""Check both sides of each native review plate and locate the visible far sleeve."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image

root=Path(sys.argv[1])
study=".scratch/35-r1-articulated-study/evidence/A-full-figure-v2"
teacher=Image.open("image.jpg").convert("RGB")
for v in "tipplane farpuff pinroll puffroll outerpuff outerroll".split():
    folder=root/(v+"24")
    pair=Image.open(folder/"axis.png").convert("RGB")
    picture=Image.open(folder/"check1/draft-fullres.png").convert("RGB")
    for x,im in ((0,teacher),(464,picture)):
        assert im.crop((520,350,980,760)).tobytes()==pair.crop((x,28,x+460,438)).tobytes()
    paths=ET.parse(folder/study/"artwork.svg")
    def edge(y):
        hits=[]
        for path in paths.iter():
            if path.get("data-part")!="A-left-sleeve":
                continue
            for ring in path.get("d").split("Z"):
                poly=[tuple(map(float,t.split(","))) for t in ring.split() if "," in t]
                for (a,b),(c,d) in zip(poly,poly[1:]+poly[:1]):
                    if min(b,d)<=y<max(b,d):
                        hits.append(a+(c-a)*(y-b)/(d-b))
        return round(min(hits),1) if hits else None
    print(v,[edge(y) for y in (480,500,520,540,560,580)])
