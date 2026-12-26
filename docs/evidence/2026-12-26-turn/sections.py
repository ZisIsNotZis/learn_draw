"""Read lower hem strata before ink, then measure visible blue runs at native size."""
from pathlib import Path
from itertools import groupby
import sys
import xml.etree.ElementTree as ET
from PIL import Image

p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
def spans(node,y):
    crossings=[]
    for poly in node.get('d').split('Z'):
        pts=[tuple(map(float,p.split(','))) for p in poly.split() if ',' in p]
        for (x,v),(u,w) in zip(pts,pts[1:]+pts[:1]):
            if min(v,w)<=y<max(v,w):
                crossings.append(x+(u-x)*(y-v)/(w-v))
    xs=sorted(crossings)
    assert len(xs)%2==0
    return [(round(a,1),round(b,1)) for a,b in zip(xs[::2],xs[1::2]) if b-a>.01]

rows = (945,960,975,990,1005,1020)

def blue_runs(path):
    image = Image.open(path).convert("RGB")
    for y in rows:
        def blue(x):
            r,g,b = image.getpixel((x,y))
            return 100<r<182 and g-r>20 and b>g and b-g<36
        print(y,[(q[0],q[-1]) for k,a in groupby(range(210),blue)
                 if k and len(q:=list(a))>=4])

print("Reference, inclusive pixels")
blue_runs("image.jpg")
root = Path(sys.argv[1])
for v in sys.argv[2:]:
    print(v,"visible sheet boundaries")
    tree = ET.parse(root/v/p/"artwork.svg")
    for y in rows:
        runs = []
        for node in tree.iter():
            name = node.get("data-part","")[2:]
            if name not in ("fold-cream","far-reverse","inner-return"):
                continue
            runs.extend((max(0,a),b,name) for a,b in spans(node,y) if b>0)
        print(y,sorted(runs))
    print(v,"inclusive pixels")
    blue_runs(root/v/"check1/draft-fullres.png")

# Each step has a distinct scope. In particular the last trial cannot
# change any underlying fill, and none may move the hip or wrist.
if sys.argv[2:] == ["lipbank","gatherhem","doublehem","boundhem"]:
    def attributes(v):
        nodes = ET.parse(root/v/p/"artwork.svg").iter()
        return {q.get("id"):q.attrib for q in nodes if q.get("id")}

    before = attributes("lipbank")
    for v,expected in (
        ("gatherhem",{"A-skirt-far-return-0","fill-A-far-reverse","fill-A-fold-cream"}),
        ("doublehem",{"fill-A-fold-cream","fill-A-inner-return"}),
        ("boundhem",{"A-skirt-inner-contact-0","A-skirt-inner-lip-0"}),
    ):
        after = attributes(v)
        changed = {k for k in before.keys()|after.keys() if before.get(k)!=after.get(k)}
        assert changed == expected, (v,changed)
        before = after
