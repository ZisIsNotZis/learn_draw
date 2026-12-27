"""Find the support of the change and identify changes to the paired gaze."""
import sys
import cv2
import numpy as np
from pathlib import Path
from xml.etree import ElementTree as ET

def read(path):
    frame=cv2.imread(str(Path(path)/'check1/draft-fullres.png'),-1)
    assert frame.shape[:2]==(1024,1024)
    fills={}
    for node in ET.parse(Path(path)/'repeat.svg').iter():
        name=node.get('data-part')
        if name and node.get('id','').startswith('fill-'):
            fills.setdefault(name,[]).append(node.attrib['d'])
    return frame,fills

(a,first),(b,second)=map(read,sys.argv[1:])
assert first.keys()==second.keys()
changed=sorted(k for k in first if first[k]!=second[k])
print(changed)
ys,xs=np.where(np.any(a!=b,axis=2))
print('bounds',xs.min(),ys.min(),xs.max(),ys.max())
for side in ('left','right'):
    for part in ('pupil','glint'):
        k='A-'+part+'-'+side
        assert first[k]==second[k],k
