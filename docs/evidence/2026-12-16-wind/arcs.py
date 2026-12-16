"""Screen-space ranges of surviving ink, independent of its enclosing fill."""
import re
import sys
from xml.etree import ElementTree as ET
from math import dist
for p in ET.parse(sys.argv[1]).iter():
    name = p.get("id","")
    if name.startswith(("A-hair-back","A-hair-streamer","A-hair-loop","A-hair-wisp","A-hair-underlock","A-hat-","A-hair-fall")):
        pts = [tuple(map(float,p)) for p in re.findall(r"(-?[0-9.]+),(-?[0-9.]+)",p.get("d"))]
        print(name,round(sum(dist(a,b) for a,b in zip(pts,pts[1:]))),
              *[tuple(map(round,q)) for q in (pts[0],pts[len(pts)//2],pts[-1])])
