"""Read visible brow outlines and check that no limb or garment changed."""
import sys
from xml.etree import ElementTree as ET
from PIL import Image
import numpy as np
def paths(file):
    return {n.get('id'):n.attrib for n in ET.parse(file).iter() if n.get('id')}
a,b=map(paths,sys.argv[1:3])
changed=sorted(k for k in a.keys()|b.keys() if a.get(k)!=b.get(k))
print(changed)
assert set(changed) <= {"fill-A-brow-left","fill-A-brow-shade","fill-A-face"}
for path in sys.argv[3:]:
    gray=np.array(Image.open(path).convert('L'))
    print(path)
    for x in (625,630,635,640):
        print(x,(np.flatnonzero(gray[218:244,x]<154)+218).tolist())
a,b=[np.asarray(Image.open(p).convert('RGB'),int) for p in sys.argv[-2:]]
y,x=np.where(abs(a-b).max(2)>3)
print(len(x),x.min(),x.max(),y.min(),y.max())
assert x.min()>600 and x.max()<680 and y.min()>200 and y.max()<260
