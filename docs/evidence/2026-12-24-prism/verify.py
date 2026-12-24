"""Audit light ownership, crossings and the native-scale comparisons."""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image

root=Path(sys.argv[1])
study=".scratch/35-r1-articulated-study/evidence/A-full-figure-v2"
teacher=Image.open("image.jpg").convert("RGB")
rays=["A-rose-stream","A-mint-stream","A-lime-rise","A-rose-return"]
urls={name+"-spectrum" for name in rays}
regions={}

def spans(ring,y):
    hits=sorted(a+(y-b)*(c-a)/(d-b) for (a,b),(c,d) in zip(ring,ring[1:]+ring[:1])
                if min(b,d)<=y<max(b,d))
    return list(zip(hits[::2],hits[1::2],strict=True))

for v in ("quillarc","prismrise","prismarc","prismboth","prismturn"):
    folder=root/(v+"24")
    svg=ET.parse(folder/study/"artwork.svg")
    picture=Image.open(folder/"check1/draft-fullres.png").convert("RGB")
    pair=Image.open(folder/"lap.png").convert("RGB")
    for x,im in [(0,teacher),(1028,picture)]:
        assert im.crop((0,600,1024,1024)).tobytes()==pair.crop((x,28,x+1024,452)).tobytes()
    paths={}
    vector={}
    for node in list(svg.getroot()):
        key=node.get("id")
        if key in rays:
            assert node.attrib["style"]=="mix-blend-mode:screen"
            paths[key]=[tuple(map(float,p.split(","))) for p in node.attrib["d"].split() if "," in p]
        elif len(node)==1 and node[0].get("id") in urls:
            key=node[0].get("id")
        else:
            continue
        vector[key]=ET.tostring(node).strip()
        svg.getroot().remove(node)
    rest=ET.canonicalize(ET.tostring(svg.getroot()),strip_text=True)
    if v=="quillarc":
        control=rest
    assert rest==control
    regions[v]=vector
    print(v)
    for y in (945,965,985,990,1005):
        print(y,{k:[(round(l,1),round(r,1)) for l,r in spans(p,y)] for k,p in paths.items()})
    if rays[3] in paths:
        for x,y,owners in ((836,945,{rays[3]}),(860,985,{rays[1]}),(833,985,{rays[1],rays[3]})):
            assert {k for k,p in paths.items() if any(l<x<r for l,r in spans(p,y))}==owners
base,rise,arc,both,turn=regions.values()
def changes(a,b):
    return {k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}
def nodes(*keys):
    return set(keys)|{k+"-spectrum" for k in keys}
assert changes(base,rise)==changes(arc,both)==nodes(rays[0],rays[2])
assert changes(base,arc)==changes(rise,both)==nodes(rays[3])
assert changes(both,turn)=={k+"-spectrum" for k in rays[:2]}
for k in rays[:2]:
    old,new=[ET.fromstring(nodeset[k+"-spectrum"])[0] for nodeset in (both,turn)]
    assert [s.attrib for s in old]==[s.attrib for s in new]
    assert old.attrib.keys()==new.attrib.keys()
    assert {name for name in old.attrib if old.get(name)!=new.get(name)}<={"x1","x2","y1","y2"}
