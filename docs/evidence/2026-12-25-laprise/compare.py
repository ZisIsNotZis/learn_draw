"""Separate coverage of the two bands and check all unrelated artwork."""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image

root=Path(sys.argv[1])
p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
def paths(v):
    return {n.get('id'):n.attrib for n in ET.parse(root/v/p/'artwork.svg').iter()
            if n.tag.endswith(('path','rect'))}
def image(v):
    return np.asarray(Image.open(root/v/'check1/draft-fullres.png').convert('RGB'))
control=paths('roundpad')
base=image('roundpad')
changes=[]
for v in ('kneeweave','hipweave','wrapweave'):
    d=paths(v)
    keys={k for k in d.keys()|control.keys() if d.get(k)!=control.get(k)}
    print(v,sorted(keys))
    assert all(k.startswith(('fill-A-underskirt-tone-','fill-A-skirt-teal','fill-A-fold-cream')) for k in keys)
    for i in (1,3):
        assert (root/v/f'check1/region-{i}.png').read_bytes()==(root/'roundpad'/f'check1/region-{i}.png').read_bytes()
    m=(image(v)!=base).any(axis=2)
    y,x=np.where(m)
    print(x.min(),x.max(),y.min(),y.max())
    changes.append(m)
left,right,both=changes
print('common',np.sum(left&right),'outside union',np.sum(both&~(left|right)))
