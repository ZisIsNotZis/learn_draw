"""Test whether changes outside the ribbon could explain different readings."""
from pathlib import Path
import sys
import cv2
import numpy as np
from xml.etree import ElementTree as ET

def plate(root):
    root=Path(root)
    svg=ET.parse(root/'repeat.svg')
    paths={p.get('id'):p.attrib for p in svg.iter() if p.tag.endswith('}path')}
    image=cv2.imread(str(root/'check1/draft-fullres.png'))
    return paths,image

a,aa=plate(sys.argv[1])
b,bb=plate(sys.argv[2])
changes={key for key in a.keys()|b.keys() if a.get(key)!=b.get(key)}
assert changes and None not in changes
print('changed paths',len(changes))
print('underlying surfaces',sorted(k for k in changes if 'A-bow-' not in k))
y,x=np.where(np.any(aa!=bb,axis=2))
print('native changed bounds',x.min(),y.min(),x.max(),y.max())
assert y.min()>400 and y.max()<710 and x.min()>400 and x.max()<800
