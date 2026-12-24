"""Measure the actual exposed area of neighbouring SVG fills after depth clipping."""
import sys
import xml.etree.ElementTree as ET

def area(d):
    total=0.
    for ring in d.split("Z"):
        pts=[tuple(map(float,q.split(","))) for q in ring.split() if "," in q]
        total+=sum(x*v-y*u for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]))/2
    return abs(total)

for p in sys.argv[1:]:
    print(p)
    for node in ET.parse(p).iter():
        if node.get("data-part","").startswith(("A-hair-fall-left","A-face","A-eye-","A-glint-","A-iris-","A-pupil-")):
            print(node.get("data-part"),round(area(node.get("d")),4))
