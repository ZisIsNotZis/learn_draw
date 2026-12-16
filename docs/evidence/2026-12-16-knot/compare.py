"""Compare all paths of the line-only control and both rendered crease endpoints."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import re
from math import dist

def paths(file):
    root = ET.parse(file)
    result = {}
    for p in root.iter():
        if p.tag.endswith("path"):
            name = p.attrib["id"]
            assert name not in result
            result[name] = p.attrib
    return result

base,crease,cinch = map(paths,sys.argv[1:])
for name in base:
    assert base[name] == crease[name],name
for label, version in (("crease",crease),("cinch",cinch)):
    for joint in ("wrap","knot"):
        prefix = "A-bow-"+joint+"-crease-"
        segments = [p["d"] for name,p in version.items() if name.startswith(prefix)]
        assert segments
        for seg in segments:
            xy = [tuple(map(float,p)) for p in re.findall(r"([0-9.]+),([0-9.]+)",seg)]
            print(label,joint,xy[0],xy[-1],round(sum(dist(a,b) for a,b in zip(xy,xy[1:])),2))
added = crease.keys()-base.keys()
assert all("-crease-" in name for name in added)
print(len(base),"original paths unchanged",len(added),"new strokes")
