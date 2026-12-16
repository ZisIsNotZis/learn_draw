"""Attribute the three reference-review crops to their actual visible layers."""
import sys
from xml.etree import ElementTree as ET
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-long-skirt"))
from areas import clip

regions = {(448,960):Counter(), (0,896):Counter(), (128,960):Counter()}
for p in ET.parse(sys.argv[1]).iter():
    name = p.get("data-part")
    if not name:
        continue
    for ring in p.get("d").split("Z"):
        pts = [tuple(map(float,t.split(","))) for t in ring.split() if "," in t]
        if not pts or max(y for x,y in pts)<896 or min(x for x,y in pts)>512:
            continue
        for (x,y),sums in regions.items():
            poly = pts
            for axis,start in enumerate((x,y)):
                poly = clip(clip(poly,axis,start,1),axis,start+64,-1)
            if poly:
                sums[name] += abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(poly,poly[1:]+poly[:1])))/2
for place,sums in regions.items():
    print(place,{k:round(v) for k,v in sums.items() if v>.5})
