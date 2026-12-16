"""Projected extents of visible material, excluding strokes and light."""
from collections import defaultdict
from xml.etree import ElementTree as ET
import sys

parts = defaultdict(list)
for e in ET.parse(sys.argv[1]).iter():
    name = e.get("data-part")
    if name:
        for ring in e.get("d").split("Z"):
            pts = [tuple(map(float,t.split(","))) for t in ring.split() if "," in t]
            # Rounded boundary fragments can be collinear even when present in XML.
            twice = sum(a*d-b*c for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1]))
            if abs(twice)>.01:
                parts[name[2:]].extend(pts)
for name in "face eye-left eye-right iris-left iris-right mouth hat-binding collar-left collar-right right-sleeve left-sleeve right-cuff bow-ribbon bodice-upper waist-band arm hand skirt-front".split():
    if not parts[name]:
        print(name, "hidden")
        continue
    x,y = zip(*parts[name])
    print(name,*[round(v,1) for v in (min(x),min(y),max(x),max(y),max(x)-min(x),max(y)-min(y),(max(x)+min(x))/2,(max(y)+min(y))/2)])
