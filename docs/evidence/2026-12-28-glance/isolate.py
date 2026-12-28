"""Test whether changes outside the face could explain different readings."""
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
print('changed IDs',sorted(k for k in changes))
y,x=np.where(np.any(aa!=bb,axis=2))
print('native changed bounds',x.min(),y.min(),x.max(),y.max())
assert y.min()>=125 and y.max()<410 and x.min()>=540 and x.max()<840
