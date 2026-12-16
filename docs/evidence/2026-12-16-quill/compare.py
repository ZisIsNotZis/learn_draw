"""Check actual SVG mark centres and the counterfactual without pen pressure."""
from itertools import combinations
from math import dist
import sys
from xml.etree import ElementTree as ET


def drawing(file):
    result = {}
    for node in ET.parse(file).iter():
        if node.get("id"):
            key = node.attrib["id"]
            assert key not in result
            result[key] = node.attrib
    return result


def points(path):
    return [tuple(map(float,t.split(","))) for t in path["d"].split() if "," in t]


def crosses(a,b,c,d):
    def orient(p,q,r):
        return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    return (orient(a,b,c)*orient(a,b,d)<0 and orient(c,d,a)*orient(c,d,b)<0)


def mid(a,b):
    return ((a[0]+b[0])/2,(a[1]+b[1])/2)


def changes(a,b):
    assert a.keys()==b.keys()
    return {k for k in a if a[k]!=b[k]}


base,pen,slim,both = map(drawing,sys.argv[1:])
controlled = {"A-hair-"+key+"-"+side+"-0"
              for key in ("loop","wisp") for side in ("inner","outer")}
for before,after in ((base,pen),(slim,both)):
    changed = changes(before,after)
    assert changed==controlled,changed
    for key in sorted(changed):
        stroke = before[key]
        line = after[key]
        assert line["fill"]==stroke["stroke"] and line["d"].endswith(" Z")
        centres,ring = points(stroke),points(line)
        assert len(ring)==2*len(centres)
        edges = list(zip(ring,ring[1:]+ring[:1]))
        assert not any(crosses(*a,*b) for a,b in combinations(edges,2)),key
        widths=[]
        for i,p in enumerate(centres):
            a,b=ring[i],ring[-1-i]
            assert dist(p,mid(a,b))<.00016
            widths.append(dist(a,b))
        assert 0<min(widths)<=max(widths)<=float(stroke["stroke-width"])+.0002
        print(key,len(centres),"tip ink",round(widths[-1],4))
for before,after in ((base,slim),(pen,both)):
    changed = changes(before,after)
    print("narrowing",sorted(changed))
    assert all("loop" in k or k.startswith("fill-A-field-") for k in changed)
    assert "fill-A-hair-loop" in changed
