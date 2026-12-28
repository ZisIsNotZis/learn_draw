"""No compositional edits or movement of paired gaze in the nasal opening probe."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
import cv2
import numpy as np

def load(folder):
    folder=Path(folder)
    im=cv2.imread(str(folder/'check1/draft-fullres.png'))
    fills={node.get('id'):node.get('d') for node in ET.parse(folder/'repeat.svg').iter()
           if node.get('id','').startswith('fill-')}
    return im,fills

(im,old),(draft,new)=map(load,sys.argv[1:])
assert old.keys()==new.keys()
changed=sorted(k for k in old if old[k]!=new[k])
print('changed',changed)
assert all(k.startswith(('fill-A-eye-','fill-A-face','fill-A-lower-lid-right','fill-A-iris-',
                         'fill-A-pupil-','fill-A-glint-')) for k in changed)
ys,xs=np.where(np.any(im!=draft,axis=2))
print('bounds',xs.min(),ys.min(),xs.max(),ys.max())
# Visible skin includes holes for overlying eye parts. Check authored
# outlines separately from the visible colour regions.
from source.full import figure as f
from unittest.mock import patch
with patch.object(f,'CUP',False),patch.object(f,'PLANE',False):
    baseline=f.build()['parts']
candidate=f.build()['parts']
assert baseline.keys()==candidate.keys()
diff={k for k in baseline if baseline[k]!=candidate[k]}
print('authored',sorted(diff))
assert diff=={'A-eye-right','A-lower-lid-right'}|{
    f'A-{part}-{side}' for part in ('iris','iris-deep','pupil','glint') for side in ('left','right')}
for side in ('left','right'):
    def centre(parts):
        pts=parts['A-pupil-'+side].outline
        return tuple(sum(values)/len(pts) for values in zip(*((p.u,p.v) for p in pts)))
    print('pupil displacement',side,np.linalg.norm(np.subtract(centre(candidate),centre(baseline))))
