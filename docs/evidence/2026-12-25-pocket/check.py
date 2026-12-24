"""Compare compiled hand paths, facing sections and the inked teal window."""
from pathlib import Path
from itertools import groupby
import sys
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image

root=Path(sys.argv[1])
p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
def paths(v):
    return {n.get('id'):n.attrib for n in ET.parse(root/v/p/'artwork.svg').iter()
            if n.get('id')}
def frame(v):
    return np.asarray(Image.open(root/v/'check1/draft-fullres.png').convert('RGB'),int)
def sections(im):
    for x in (730,750):
        def pale(y):
            r,g,b=im[y,x]
            return b>g+6 and b>r+24 and r>90
        print(x,[(a[0],a[-1]) for yes,run in groupby(range(760,935),pale)
                 if yes and len(a:=list(run))>=4])
sections(np.asarray(Image.open('image.jpg').convert('RGB'),int))
control=paths('roundpad')
for v in ('sharedfold','shortleaf','drawleaf','boundleaf','hipgrain'):
    d=paths(v)
    changed={k for k in control.keys()|d.keys() if control.get(k)!=d.get(k)}
    print(v,sorted(changed))
    assert all(k.startswith(('fill-A-underskirt','fill-A-skirt-teal','fill-A-skirt-front','A-skirt-hem-trim')) for k in changed)
    im=frame(v)
    sections(im)
    if v in ('sharedfold','hipgrain'):
        parent='roundpad' if v=='sharedfold' else 'boundleaf'
        delta=abs(im-frame(parent)).max(axis=2)
        print('diagonal only',np.count_nonzero(delta),delta.max())
# Check the alleged lost hand at native resolution, separately from the wrist gap.
a,b=frame('roundpad'),frame('hipgrain')
for y0 in (835,845,855):
    d=abs(a[y0:910,780:880]-b[y0:910,780:880])
    print('hand',y0,d.max(),np.count_nonzero(d))
