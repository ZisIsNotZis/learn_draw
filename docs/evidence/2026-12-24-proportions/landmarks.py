"""Visible extents and cross sections of named fills, excluding ink and light."""
from collections import defaultdict
import sys
from xml.etree import ElementTree as ET
rings=defaultdict(list)
for node in ET.parse(sys.argv[1]).iter():
    if part:=node.get("data-part"):
        for ring in node.get("d").split('Z'):
            points=[tuple(map(float,t.split(','))) for t in ring.split() if ',' in t]
            if points:
                rings[part[2:]].append(points)
for name,regions in rings.items():
    if name.startswith(('fold','finger','skirt','blouse','glint','brow','lash','upper','iris','hair-')) and name not in ('hair-fall-right','hair-underlock','hair-fall-left'):
        continue
    xs,ys=zip(*(p for poly in regions for p in poly))
    print(name,*map(round,(min(xs),min(ys),max(xs),max(ys))))
for y in (275,325,345,410,440,460,480,500,520,550,580,600,630,660,700,830):
    runs=[]
    for name,regions in rings.items():
        xs=sorted(x+(y-a)*(u-x)/(b-a) for poly in regions for (x,a),(u,b) in zip(poly,poly[1:]+poly[:1]) if min(a,b)<=y<max(a,b))
        for left,right in zip(xs[::2],xs[1::2],strict=True):
            if right>550 and right-left>2:
                runs.append((round(left),round(right),name))
    print(y,*[f"{n}:{a}-{b}" for a,b,n in sorted(runs)])
