"""Separate the change in stroke occlusion from depth-resolved surface coverage."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET

def paths(d):
    svg=Path(d)/'.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/artwork.svg'
    return {p.attrib['id']:p.attrib for p in ET.parse(svg).iter() if p.tag.endswith('path')}

old,new=map(paths,sys.argv[1:])
changes={k for k in old.keys()|new.keys() if old.get(k)!=new.get(k)}
print(sorted(changes))
assert changes and all(k.startswith('A-hair-brow-') for k in changes)
