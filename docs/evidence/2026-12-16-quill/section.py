"""Read the branch centre, width and junction directly on its generating sheet."""
from source.full import figure
from math import dist
import json
import sys

scene = figure.build()
parts = scene["parts"]
parent = parts["A-hair-streamer"].grid[-1]
summary = {}
for key,root in (("wisp",parent[1:]),("loop",parent[:2])):
    rows = parts["A-hair-"+key].grid
    assert rows[0]==root
    widths = [dist(a[:2],b[:2]) for a,b in rows]
    centres = [[round((x+y)/2,8) for x,y in zip(a,b)] for a,b in rows]
    print(key,len(rows),*[round(w,3) for w in (widths[0],max(widths),widths[-1])],file=sys.stderr)
    summary[key]=dict(centres=centres,root=root,end=rows[-1])
print(json.dumps(summary))
