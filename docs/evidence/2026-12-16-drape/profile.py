"""Read projected cloth after occlusion, with signed area for holes."""
from pathlib import Path
from xml.etree import ElementTree as ET
from collections import Counter
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-long-skirt"))
from areas import clip


def profile(path):
    edge = {x:(float("inf"),"") for x in (225,320,400,480,540,580)}
    totals = Counter()
    for e in ET.parse(path).iter():
        name = e.get("data-part","")
        if not name.startswith(("A-skirt","A-fold","A-far","A-hand","A-arm","A-underskirt")):
            continue
        for ring in e.get("d").split("Z"):
            pts = [tuple(map(float,q.split(","))) for q in ring.split() if "," in q]
            if not pts:
                continue
            if name not in ("A-far-arm","A-arm","A-hand"):
                for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1]):
                    for x in edge:
                        if min(a,c)<=x<max(a,c):
                            edge[x] = min(edge[x],(b+(d-b)*(x-a)/(c-a),name))
            for axis in (0,1):
                pts=clip(clip(pts,axis,0,1),axis,1024,-1)
            totals[name] -= sum(a*d-b*c for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1]))/2
    print([(x,round(y,1),owner) for x,(y,owner) in edge.items()])
    print({k:round(v,1) for k,v in totals.items()})
    return edge

before,after = map(profile,sys.argv[1:])
assert after[480][0] > before[480][0]
