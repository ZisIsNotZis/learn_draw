"""Compare the actual terminal section of each sleeve to the cuff top."""
from source.full import figure
from math import dist
parts = figure.build()["parts"]
for side in ("left","right"):
    def world(name):
        p = parts[f"A-{side}-{name}"]
        return [p.frame.support().local_to_world(q) for q in p.outline]
    points = world("sleeve")
    for end in world("cuff")[:2]:
        match = min(points,key=lambda p:dist(p,end))
        print(side,tuple(round(v,4) for v in end), tuple(round(v,4) for v in match),dist(match,end))
        assert dist(match,end)<1e-9
