"""Verify what actually survived projection and clipping in the check."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
import numpy as np
from PIL import Image

def fixed(path):
    return [(e.tag,e.attrib) for e in ET.parse(path).iter()
            if 'underlock' not in e.get('id','')]

def rgb(path):
    return np.array(Image.open(path/'check/draft-fullres.png').convert('RGB'),int)

old,new=map(Path,sys.argv[1:])
assert fixed(old/'tint.svg')==fixed(new/'edge.svg')
before,after=map(rgb,(old,new))
y,x=np.where(np.max(abs(before-after),axis=2)>3)
print('change >3',len(x),x.min(),x.max(),y.min(),y.max())
teacher=np.array(Image.open("image.jpg").convert("RGB"),int)
for row in (940,960,980,1000,1023):
    runs=[]
    for im in (teacher,before,after):
        r,g,b=im[row,950:].T
        xx=np.where((b>g+15)&(r>g+4)&(b>r+6)&(g>85))[0]+950
        runs.append((xx.min(),xx.max()) if len(xx) else None)
    print(row,runs)
# Violet belongs on the bottom and right edges, with an open
# interval of water between its return and the dark train.
assert runs[1] is None and runs[2] and runs[2][1]==after.shape[1]-1
r,g,b=after[-1,950:runs[2][0]].T
assert np.any((g>r+35)&(g>b+15)&(g>150))
