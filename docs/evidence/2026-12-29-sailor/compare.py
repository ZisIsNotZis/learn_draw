"""Verify actual framing and facial features stay fixed across the clothing change."""
from PIL import Image
from pathlib import Path
from xml.etree import ElementTree as ET
import numpy as np
import sys
old,out=map(Path,sys.argv[1:])
def face(file):
    return {e.get('id'):e.attrib for e in ET.parse(file).iter()
            if e.get('id','').startswith(('fill-A-face','fill-A-iris','fill-A-lash','fill-A-eye','fill-A-mouth','fill-A-nose','fill-A-pupil','fill-A-hat-'))}
a,b=face(old/'bearing.svg'),face(out/'sailor.svg')
assert a==b and len(a)>12
print(len(a),'fixed paths')
def native(d):
    assert 'draft-fullres.png' in (d/'check/report.txt').read_text()
    return np.asarray(Image.open(d/'check/draft-fullres.png').convert('RGB'),int)
y,x=np.where(abs(native(out)-native(old)).max(axis=2)>3)
print('change',len(x),x.min(),x.max(),y.min(),y.max())
