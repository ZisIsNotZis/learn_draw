"""Only paint coverage may change. Verify the underlying visible regions."""
from pathlib import Path
from xml.etree import ElementTree as E
import sys
import numpy as np
from PIL import Image

a,b=map(Path,sys.argv[1:])
def paths(file):
    return {n.get('id'):n.get('d') for n in E.parse(file).iter() if n.get('d')}
old,new=paths(a/'pen.svg'),paths(b/'skin.svg')
combined=new.pop('skin-continuity')
assert old==new
assert combined==' '.join(n.get('d') for n in E.parse(b/'skin.svg').iter()
                          if n.get('data-part') and n.get('fill')=='url(#wash-brim)')
def pixels(root):
    return np.asarray(Image.open(root/'check/draft-fullres.png').convert('RGB'),int)
u,v=pixels(a),pixels(b)
d=abs(u-v).max(2)
print(len(old),u[304,640],v[304,640])
for threshold in (0,3,15,40):
    y,x=np.where(d>threshold)
    if len(x): print(threshold,len(x),x.min(),x.max(),y.min(),y.max())
assert tuple(v[304,640])==(245,234,217)
assert d.max()<=15, 'check paint order at the hairline'
