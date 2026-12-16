"""Compare actual emitted scene geometry, independent of rendering order."""
from collections import defaultdict
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from source.full import assemble_full, figure
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-hat"))
from crossings import bbox, overlaps, intersect, depth_plane


def paths(file):
    shapes = defaultdict(list)
    for node in ET.parse(file).iter():
        if node.tag.endswith("path"):
            key = node.attrib["id"]
            shapes[key].append(node.attrib)
    return shapes

old,new = map(paths,sys.argv[1:])
assert not any("visible-neck-skin" in key or "neck-hollow" in key for key in new)
changed = [key for key in old.keys()|new.keys() if old.get(key)!=new.get(key)]
other = [key for key in changed if not any(k in key for k in ("neck","collar"))]
print("changed outside neck/collar",sorted(other))
for key in old.keys()|new.keys():
    if key.startswith(("fill-A-eye","fill-A-iris","fill-A-pupil","fill-A-lash","fill-A-face",
                       "fill-A-arm","fill-A-far-arm","fill-A-hand","A-field-")):
        assert old.get(key)==new.get(key),key

faces = assemble_full.scene_faces(figure.build())
bounds = [(tri,name,bbox(tri),depth_plane(tri)) for tri,_,name in faces]
for tri,name,box,_ in bounds:
    if name.startswith(("A-neck","A-collar-")):
        for other,owner,rect,plane in bounds:
            if owner != name and plane and overlaps(box,rect):
                assert not intersect(tri,other,plane),(name,owner)
print("no transverse neck or collar crossings")
assert all(len(nodes)==1 for nodes in new.values())
