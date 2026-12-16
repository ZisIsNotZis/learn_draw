"""Check actual jaw vertices and the open V between the two collar leaves."""
import sys
from itertools import combinations
from pathlib import Path
from source.full import figure as f
from source.parts import families as fam
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import inside, edges, crosses

scene = f.build()
parts = scene["parts"]
assert not {"A-neck-hollow","A-visible-neck-skin"}.intersection(parts)
neck = parts["A-neck"]
def points(p):
    return [p.frame.support().local_to_world(q) for q in p.outline]
shared = set(points(neck)) & set(points(parts["A-face"]))
print("common jaw vertices",len(shared))
assert len(shared)>=3
for obj in ("A-neck","A-collar-left","A-collar-right"):
    assert not any(crosses(a,b) for a,b in combinations(edges(parts[obj].outline),2)),obj
# Probe the actual inner edges from throat to the collar stands.
left,right = (parts["A-collar-"+side].outline for side in ("left","right"))
length = len(fam._bezier(*((0,0),)*4))
misses = []
for i in range(1,length):
    a,b = left[i],right[i]
    for t in (.02,.25,.5,.75,.98):
        p = f.Point(a.u+t*(b.u-a.u),a.v+t*(b.v-a.v))
        if not inside(neck.outline,p):
            misses.append((i,t,round(p.u),round(f.HEIGHT-p.v)))
print("uncovered samples",len(misses),misses[:8])
assert not misses
