"""Check whether two inked banks leave any room for colour at a hair tip."""
from math import dist
from xml.etree import ElementTree as ET
from source.full import figure as f
import sys

paths = {e.get("id"): e for e in ET.parse(sys.argv[1]).iter() if e.get("data-class")=="hair_edge"}
print("hair paths",len(paths),{p.get("stroke-width") for p in paths.values()})
parts = f.build()["parts"]
for key in ("wisp","loop"):
    name = "A-hair-"+key
    rows = parts[name].grid
    gap = [dist(row[0][:2],row[-1][:2]) for row in rows]
    strokes = []
    for col, label in ((0,"outer"),(-1,"inner")):
        path = paths[name+"-"+label+"-0"]
        assert path.get("stroke-linecap")=="round"
        end = tuple(map(float,path.get("d").split()[-1].split(",")))
        x,y,_ = rows[-1][col]
        assert dist(end,(x,f.HEIGHT-y)) < .0001
        strokes.append(float(path.get("stroke-width")))
    reach = sum(strokes)/2
    print(key,"root, max, tip",gap[0],max(gap),gap[-1],
          "cap overlap",reach-gap[-1],"tip envelope",reach+gap[-1])
    assert gap[-1]<reach
