"""Find the first opaque figure boundary below the curl from emitted fills."""
import sys
import xml.etree.ElementTree as ET
paths=list(ET.parse(sys.argv[1]).iter())
for x in (50,170,230,320,380,430,480,520):
    hits=[]
    for p in paths:
        name=p.get("data-part")
        if not name:
            continue
        for ring in p.get("d").split("Z"):
            poly=[tuple(map(float,t.split(","))) for t in ring.split() if "," in t]
            for (a,b),(c,d) in zip(poly,poly[1:]+poly[:1]):
                if min(a,c)<=x<max(a,c):
                    y=b+(d-b)*(x-a)/(c-a)
                    if 630<y<850:
                        hits.append((round(y,1),name))
    print(x,sorted(hits)[:3])
