"""Check internal cancellation and bound signed area change after export."""
from collections import Counter
from xml.etree import ElementTree as ET
import sys
from boundary import outline


def edges(d):
    net = Counter()
    for ring in d.split("Z"):
        pts = [tuple(round(10000*float(a)) for a in t.split(",")) for t in ring.split() if "," in t]
        for a,b in zip(pts,pts[1:]+pts[:1]):
            net[a,b] += 1
            net[b,a] -= 1
    return +net


def area(net):
    return sum((x*v-y*u)*n for ((x,y),(u,v)),n in net.items())/2e8


tile = "M 0,0 L 2,0 L 2,1 L 0,1 Z "
pair = "M 0,1 L 1,1 L 2,1 L 2,2 L 0,2 Z "
assert edges(outline(tile+pair)) == edges("M 0,0 L 2,0 L 2,1 L 2,2 L 0,2 L 0,1 Z")
hole = "M 0.1,0.1 L 0.1,0.4 L 0.4,0.4 L 0.4,0.1 Z "
for d in (tile+hole, tile*2, tile+pair.replace(",1",",1.0001"),tile+"M 2,1 L 3,1 L 3,2 Z"):
    assert edges(outline(d)) == edges(d)
assert edges(tile) != edges(tile.replace("2,1","2,1.01"))

original,control,study = [list(ET.parse(name).iter()) for name in sys.argv[1:]]
changes = {}
for a,b,c in zip(original,control,study,strict=True):
    assert a.tag==b.tag==c.tag
    if a.get("id","").startswith("fill-"):
        assert a.get("fill-rule")=="nonzero"
        raw,short,new = [edges(node.attrib.pop("d")) for node in (a,b,c)]
        assert raw==short
        changes[a.get("id")] = abs(area(new)-area(raw))
    assert a.attrib==b.attrib==c.attrib
print(len(changes),sum(changes.values()),max(changes.items(),key=lambda x:x[1]))
