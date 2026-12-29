"""Check that only the ink at the turn and the fringe dye changed."""
from xml.etree import ElementTree as ET
import sys
def fixed(file):
    paths={}
    for e in ET.parse(file).iter():
        k=e.get('id','')
        if k.startswith(('A-hair-bangs-hair_edge','A-hair-temple-hair_edge')):
            continue
        if k=='fill-A-hair-bangs':
            print(k,e.attrib.pop('fill'))
        if k:
            assert k not in paths
            paths[k]=e.attrib
    return paths
a,b=map(fixed,sys.argv[1:])
assert a==b and len(a)>300
print(len(a),'fixed elements')
