"""Confirm ink-only changes, native review crops and the two teacher strokes."""
from pathlib import Path
from itertools import groupby
from PIL import Image
import sys
import xml.etree.ElementTree as ET

root=Path(sys.argv[1])
study=".scratch/35-r1-articulated-study/evidence/A-full-figure-v2"
teacher=Image.open("image.jpg").convert("RGB")
edge={f"A-skirt-selvedge-{i}" for i in range(3)}
pull={"A-skirt-valley-grip-0"}
rest={}
lines={}
for v,control,marks in (("quillarc","quillarc",set()),("prismturn","prismturn",set()),
                        ("sidedark","quillarc",edge),("sideglow","prismturn",edge),
                        ("gripdent","prismturn",pull),("gripedge","prismturn",edge|pull)):
    folder=root/(v+"24")
    pair=Image.open(folder/"grasp.png").convert("RGB")
    picture=Image.open(folder/"check1/draft-fullres.png").convert("RGB")
    for x,im in ((0,teacher),(304,picture)):
        assert im.crop((720,690,1020,1020)).tobytes()==pair.crop((x,28,x+300,358)).tobytes()
    svg=ET.parse(folder/study/"artwork.svg")
    actual=set()
    for node in list(svg.getroot()):
        key=node.get("id")
        if key in edge|pull:
            assert lines.setdefault(key,node.attrib)==node.attrib and key not in actual
            actual.add(key)
            svg.getroot().remove(node)
    assert actual==marks
    rest[v]=ET.canonicalize(ET.tostring(svg.getroot()),strip_text=True)
    assert rest[v]==rest[control]

grey=teacher.convert("L")
for limit in (63,67):
    for y in (878,890,902,914,926,938):
        spans=[(xs[0],xs[-1]) for dark,run in groupby(range(815,880),lambda x:grey.getpixel((x,y))<limit)
               if dark and (xs:=list(run))]
        print(limit,y,spans)
