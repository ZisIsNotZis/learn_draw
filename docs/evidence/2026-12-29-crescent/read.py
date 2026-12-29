"""Bind the native diagnostic to the checked pair; verify pose isolation."""
import sys
from pathlib import Path
from PIL import Image
import numpy as np
from xml.etree import ElementTree as ET
parent,out=map(Path,sys.argv[1:])
def native(folder):
    check=folder/'check'
    assert 'draft-fullres.png' in (check/'report.txt').read_text()
    return Image.open(check/'draft-fullres.png').convert('RGB')
a,b=map(native,(parent,out))
y,x=np.where(abs(np.asarray(a,int)-np.asarray(b,int)).max(axis=2)>3)
print(len(x),x.min(),x.max(),y.min(),y.max())
assert 590<x.min() and x.max()<680 and 200<y.min() and y.max()<330
def near(file):
    return {el.get('id'):el.attrib for el in ET.parse(file).iter()
            if '-right' in el.get('id','') and el.get('d')}
old,new=near(parent/'bearing.svg'),near(out/'crescent.svg')
assert old==new and 'fill-A-iris-right' in new
print(len(new),'fixed right-side paths')
a.save(out/'68.png')
b.save(out/'31.png')
Image.open('image.jpg').convert('RGB').save(out/'49.png')
