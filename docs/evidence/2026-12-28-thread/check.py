"""Compare analytic arm sections with the outlines actually delivered to SVG."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

pred=np.loadtxt(sys.argv[1])
assert np.array_equal(pred[:,0],np.arange(430,740))
names=['A-left-sleeve','A-left-cuff','A-far-arm']
actual=np.zeros_like(pred[:,1:4])
for node in ET.parse(sys.argv[2]).iter():
    name=node.get('data-part')
    if name not in names or not node.get('id','').startswith('fill-'):continue
    for y,spans in sections(node.get('d')).items():
        if 430<=y<740:
            actual[y-430,names.index(name)]+=sum(b-a for a,b in union(spans))
error=np.abs(pred[:,1:4]-actual)
print('max absolute width error',error.max(axis=0))
print('no surface in rows 480–699',np.flatnonzero(actual[50:270].sum(1)==0)+480)
print('forearm mean rows 620–650',actual[190:221,2].mean())
assert np.allclose(pred[:,1:4],actual,atol=.1)
