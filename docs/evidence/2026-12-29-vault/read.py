"""Blind native crops of checked images. Verify the gaze contrast first."""
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image
import numpy as np
import sys
reserve,out=map(Path,sys.argv[1:])
def read(root):
    assert 'draft-fullres.png' in (root/'report.txt').read_text()
    return Image.open(root/'draft-fullres.png').convert('RGB').crop((405,0,1024,505))
images={'28':read(out/'still'),'61':read(out/'check'),'43':read(reserve/'check'),
        '96':Image.open('image.jpg').convert('RGB').crop((405,0,1024,505))}
for key in ('28','43'):
    diff=abs(np.array(images[key],int)-np.array(images['61'],int))
    y,x=np.where(diff.max(2)>3)
    print(key,len(x),x.min()+405,x.max()+405,y.min(),y.max())
    assert x.min()+405>580 and x.max()+405<790 and y.min()>200 and y.max()<320
def lash(path):
    return {e.get('id'):e.get('d') for e in ET.parse(path).iter()
            if e.get('data-part','').startswith('A-lash-')}
a,b=map(lash,[out/'still.svg',out/'vault.svg'])
assert len(a)==2 and a==b
for key,image in images.items():
    image.save(out/(key+'.png'))
