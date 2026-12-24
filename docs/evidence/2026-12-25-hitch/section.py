"""Separate the facing's raw extent, exposed fill and post-ink pale intervals."""
from pathlib import Path
from itertools import groupby
import sys
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image,ImageChops
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-screens'))
from spans import slices
p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
def runs(rows):
    return [(v[0],v[-1]) for _,group in groupby(enumerate(rows),lambda q:q[1]-q[0])
            if len(v:=[int(j) for _,j in group])>2]
def sample(im):
    rgb=np.asarray(im).astype(int)
    for x in (765,775,785,795):
        r,g,b=rgb[730:830,x].T
        print(x,*[runs(np.flatnonzero((g>165)&(b>185)&(g>r+gap)&(b>g+8))+730)
                  for gap in (15,20,30,40)])
print('teacher')
sample(Image.open('image.jpg').convert('RGB'))
for name in sys.argv[2:] or ('recede','saddle','tuck','flare'):
    root=Path(sys.argv[1])/name
    print(name)
    im=Image.open(root/'check1/draft-fullres.png').convert('RGB')
    sample(im)
    if name=='recede': control=im
    else:
        print('bounds',ImageChops.difference(im,control).getbbox())
        for n in range(1,4):
            rel=f'check1/region-{n}.png'
            assert (root/rel).read_bytes()==(root.parent/'recede'/rel).read_bytes()
    bands=[slices(node,1) for node in ET.parse(root/p/'artwork.svg').iter()
           if node.get('data-part')=='A-underskirt']
    for x in (765,775,785,795):
        print('exposed',x,runs([j for j in range(730,830)
            if any(lo<=x+.5<hi for band in bands for lo,hi in band[j])]))
