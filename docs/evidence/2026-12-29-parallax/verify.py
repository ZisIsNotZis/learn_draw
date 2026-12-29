"""Hold the rest of the portrait and its depth result fixed."""
from xml.etree import ElementTree as ET
from PIL import Image
from pathlib import Path
import numpy as np
import sys
parent,out=map(Path,sys.argv[1:])
def records(file):
    return {el.get('id'):el.attrib for el in ET.parse(file).iter() if el.get('id')}
old,new=records(parent/'bearing.svg'),records(out/'parallax.svg')
for key in sorted(old.keys()|new.keys()):
    if old.get(key)!=new.get(key):
        print(key)
a,b=[np.asarray(Image.open(d/'check/draft-fullres.png').convert('RGB'),dtype=int)
     for d in (parent,out)]
y,x=np.where(abs(a-b).max(axis=2)>3)
print('changed',len(x),x.min(),x.max(),y.min(),y.max())
assert x.min()>500 and y.max()<420
