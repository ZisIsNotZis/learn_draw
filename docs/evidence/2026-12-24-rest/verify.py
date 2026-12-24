"""Verify native comparison panes and isolate the two facial marks."""
import re
from pathlib import Path
from PIL import Image
import sys
import xml.etree.ElementTree as ET

root=Path(sys.argv[1])
study=".scratch/35-r1-articulated-study/evidence/A-full-figure-v2"
teacher=Image.open("image.jpg").convert("RGB")
base=None
mouths={}
noses={}
for v in "gripedge lipseat lipline lipboth tipplane tipink tipboth".split():
    folder=root/(v+"24")
    pair=Image.open(folder/"face.png").convert("RGB")
    picture=Image.open(folder/"check1/draft-fullres.png").convert("RGB")
    for x,im in ((0,teacher),(258,picture)):
        assert im.crop((576,180,830,408)).tobytes()==pair.crop((x,28,x+254,256)).tobytes()
    svg=ET.parse(folder/study/"artwork.svg").getroot()
    for marks,key in ((mouths,"fill-A-mouth"),(noses,"A-nose-0")):
        node,=[n for n in svg if n.get("id")==key]
        marks[v]=node.attrib
        svg.remove(node)
    # Face visibility subtracts the lip footprint. Triangulation
    # can insert collinear vertices on its opposite winding.
    face,=[n for n in svg if n.get("id")=="fill-A-face"]
    rings=face.get("d").split("M")
    def points(path):
        return [complex(float(x),float(y)) for x,y in re.findall(r"([\d.]+),([\d.]+)",path)]
    lip=points(mouths[v]["d"])
    hole,=[s for s in rings if set(points(s)) & set(lip)]
    boundary=points(hole)
    assert set(lip)<=set(boundary)
    for z in boundary:
        assert any(abs(z-a)+abs(z-b)-abs(a-b)<.0002 for a,b in zip(lip,lip[1:]+lip[:1]))
    rings.remove(hole)
    # Subdivisions on the chin also depend on triangulation.
    # Check every vertex in both directions at SVG rounding precision.
    def follows(chain,other):
        for z in chain:
            for a,b in zip(other,other[1:]+other[:1]):
                t=max(0,min(1,((z-a)/(b-a)).real)) if a!=b else 0
                if abs(z-a-t*(b-a))<.0002:
                    break
            else:
                raise AssertionError((v,z))
    contours=[points(s) for s in rings if s]
    if base is None:
        original=contours
    for a,b in zip(original,contours,strict=True):
        follows(a,b)
        follows(b,a)
    face.attrib.pop("d")
    rest=ET.canonicalize(ET.tostring(svg),strip_text=True)
    if base is None:
        base=rest
    assert rest==base
    if v.startswith("tip"):
        assert mouths[v]==mouths["lipboth"]
    else:
        assert noses[v]==noses["gripedge"]
assert len({m["d"] for m in mouths.values()})==4
assert len({tuple(sorted((k,x) for k,x in m.items() if k!="d")) for m in mouths.values()})==1
assert noses["tipplane"]["d"]!=noses["lipboth"]["d"]
for v in ("tipplane","tipink","tipboth"):
    path=noses["lipboth" if v=="tipink" else "tipplane"]["d"]
    tone="#e0b9a4" if v=="tipplane" else "#674247"
    assert noses[v]==dict(noses["lipboth"],d=path,stroke=tone)
