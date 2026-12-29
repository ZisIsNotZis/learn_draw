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
def stable(file):
    return {el.get('id'):el.attrib for el in ET.parse(file).iter()
            if el.get('id','').startswith(('fill-A-skirt','fill-A-arm','fill-A-hand',
                  'fill-A-finger','fill-A-right-sleeve','fill-A-left-sleeve','A-field-'))}
before,after=stable(parent/'bearing.svg'),stable(out/'facet.svg')
assert {k for k in before.keys()|after.keys() if before.get(k)!=after.get(k)}=={"fill-A-right-sleeve"}
print(len(before)-1,'fixed elements')
a.save(out/'81.png')
b.save(out/'46.png')
Image.open('image.jpg').convert('RGB').save(out/'35.png')
