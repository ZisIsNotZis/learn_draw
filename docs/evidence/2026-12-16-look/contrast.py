"""Check that the two factors separate in the clipped full-scene export."""
from xml.etree import ElementTree as ET
import sys


def drawing(filename):
    paths = {}
    for node in ET.parse(filename).iter():
        if node.tag.endswith(("path","rect")):
            name = node.attrib["id"]
            assert name not in paths
            paths[name] = node.attrib
    return paths


def changes(a,b):
    return {k for k in a.keys() | b.keys() if a.get(k)!=b.get(k)}


base, focus, lid, both = map(drawing,sys.argv[1:])
for a,b in ((base,focus),(lid,both)):
    delta = changes(a,b)
    print("focus",sorted(delta))
    assert all(k.startswith(("fill-A-pupil-","fill-A-glint-","fill-A-iris-")) for k in delta)
for a,b in ((base,lid),(focus,both)):
    delta = changes(a,b)
    print("lid",sorted(delta))
    assert all(k.startswith(("fill-A-upper-lid-","fill-A-lash-","fill-A-eye-",
                             "fill-A-iris-","fill-A-face","A-lash-root-")) for k in delta)
for side in ("left","right"):
    for mark in ("pupil","glint"):
        key = "fill-A-"+mark+"-"+side
        assert base[key]["d"] != focus[key]["d"] == both[key]["d"]
    for mark in ("upper-lid","lash","eye"):
        key = "fill-A-"+mark+"-"+side
        assert lid[key]["d"] == both[key]["d"]
        assert lid[key] != base.get(key)

# Adjacent materials at the parting and on the near side of the fringe.
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-current"))
from profile import nodes, spans
scene = nodes(sys.argv[-1])
for x in (630,680,760,800,840):
    print(x, [(name[7:],round(a,1),round(b,1)) for a,b,name in spans(scene,x)
              if 60<a<244 and b-a>1])
