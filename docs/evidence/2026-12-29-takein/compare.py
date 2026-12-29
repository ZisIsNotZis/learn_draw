"""Check light, camera and non-lap invariants in the final SVG pair."""
from xml.etree import ElementTree as ET
from PIL import Image
import numpy as np
import sys
def elements(path):
    return {n.get('id'):n.attrib for n in ET.parse(path).iter() if n.get('id')}
a,b=map(elements,sys.argv[1:3])
changes=sorted(k for k in a.keys()|b.keys() if a.get(k)!=b.get(k))
print('changed ids',len(changes),changes[:20])
assert all(k.startswith(("A-skirt-","fill-A-fold-","fill-A-skirt-","fill-A-underskirt-")) for k in changes)
for key in changes:
    node=a.get(key) or b[key]
    assert node.get('style')!='mix-blend-mode:screen'
    assert not key.endswith('-spectrum')
    assert not key.startswith('A-field')
before,after=[np.asarray(Image.open(p).convert('RGB'),int) for p in sys.argv[3:5]]
y,x=np.where(abs(before-after).max(2)>3)
print('changed samples',len(x),x.min(),y.min(),x.max(),y.max())
for p in (before,after):
    print('x280',[(y,tuple(map(int,p[y,280]))) for y in range(790,901,10)])
