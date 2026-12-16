"""Read the actual left envelope of the depth-resolved figure at the far knee."""
import math
import sys
from xml.etree import ElementTree as ET
from source.full import figure as f

far,near,hip = f.LAYOUT["lap_supports"]
step = (near[0]-far[0])/16
levels = [far[1]+k*step for k in (-1,0,1,2,3)]
left = {y:(math.inf,"") for y in levels}
length = {}
tones = {}
for e in ET.parse(sys.argv[1]).iter():
    name = e.get("data-part")
    if name:
        tones[name] = e.get("fill")
        for ring in e.get("d").split("Z"):
            pts = [tuple(map(float,t.split(","))) for t in ring.split() if "," in t]
            for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1]):
                for y in levels:
                    if min(b,d)<=y<max(b,d):
                        x = a+(c-a)*(y-b)/(d-b)
                        left[y] = min(left[y],(x,name))
    elif e.get("id","").startswith("A-skirt-") and e.get("stroke"):
        pts = [tuple(map(float,t.split(","))) for t in e.get("d").split() if "," in t]
        key = e.get("id").rsplit("-",1)[0]
        length[key] = length.get(key,0)+sum(map(math.dist,pts,pts[1:]))
assert tones["A-fold-cream"]==tones["A-skirt-front"]
assert abs(left[far[1]][0]-far[0])<.01
for y,(x,name) in left.items():
    print(round(y,2),round(x,2),name)
print("degrees below left horizontal", [round(math.degrees(math.atan2(step,left[a][0]-left[b][0])),1)
                                       for a,b in zip(levels,levels[1:])])
for key,_,_,pts,_ in f.lap_marks(f.lower_parts()):
    print(key,round(sum(map(math.dist,pts,pts[1:]))),round(length.get(key,0)))
