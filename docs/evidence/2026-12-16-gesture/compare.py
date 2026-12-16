"""Compare emitted paths and report only genuinely new ink."""
import sys
from xml.etree import ElementTree as ET

def paths(svg):
    result = {}
    for node in ET.parse(svg).iter():
        if node.tag.endswith("path"):
            key = node.attrib["id"]
            assert key not in result
            result[key] = node.attrib
    return result

base,detail = map(paths,sys.argv[1:])
for key,value in base.items():
    assert detail[key]==value,key
print(len(base),"unchanged paths")
extra = detail.keys()-base.keys()
assert any(k.startswith("A-blouse-placket-") for k in extra)
for name in sorted(extra):
    assert name.startswith(("A-blouse-placket-","A-blouse-tuck-","A-blouse-pinch-"))
    path = detail[name]["d"].split()
    print(name,path[1],path[-1])
