"""Prove that only regrouping and dye of the same visible train triangles changed."""
from collections import Counter
from xml.etree import ElementTree as ET
import sys

def split(path):
    fragments=Counter()
    tones=set()
    rest=[]
    for node in ET.parse(path).getroot():
        if node.get("data-part")=="A-skirt-teal":
            fragments.update(s.strip() for s in node.get("d").split("Z") if s.strip())
            tones.add(node.get("fill"))
        else:
            rest.append(ET.tostring(node))
    return fragments,tones,rest
plain,base,a=split(sys.argv[1])
shaded,dyes,b=split(sys.argv[2])
assert plain==shaded and plain
assert base=={"#29546a"} and dyes==base|{"#193e56"}
assert a==b
print(len(a),"other SVG elements unchanged",sum(plain.values()),"deep skirt fragments")
