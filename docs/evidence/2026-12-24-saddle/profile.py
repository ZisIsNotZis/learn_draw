"""Find the first opaque figure boundary below the curl from emitted fills."""
import sys
import xml.etree.ElementTree as ET
paths=list(ET.parse(sys.argv[1]).iter())
for x in (380,405,430,445,460,475,480,500,520,540):
    hits=[]
    for p in paths:
        name=p.get("data-part")
        if p.get("id")=="A-ice-crest":
            name=p.get("id")
        if not name or not name.startswith(("A-ice-", "fill-A-", "A-fold-","A-skirt-","A-underskirt","A-far-reverse")):
            continue
        for ring in p.get("d").split("Z"):
            poly=[tuple(map(float,t.split(","))) for t in ring.split() if "," in t]
            for (a,b),(c,d) in zip(poly,poly[1:]+poly[:1]):
                if min(a,c)<=x<max(a,c):
                    y=b+(d-b)*(x-a)/(c-a)
                    if 630<y<850:
                        hits.append((round(y,1),name))
                        if p.get("id")=="fill-A-underskirt-tone-29354d":
                            hits.append((round(y,1),p.get("id")))
    print(x, sorted(h for h in hits if not h[1].startswith(("A-ice-", "fill-A-")))[:3])
    for key in ("A-ice-crest","fill-A-underskirt-tone-29354d"):
        edges=sorted(y for y,n in hits if n==key)
        if edges:
            print(x,key,edges)
