"""Native midtones and visible crease positions, after all occlusion."""
from PIL import Image
from xml.etree import ElementTree as ET
import sys,numpy as np
for path in sys.argv[1:]:
    print(path)
    if path.endswith('.svg'):
        for n in ET.parse(path).iter():
            key=n.get('id','')
            if not key.startswith(('A-blouse-','A-waist-')) or not n.get('d'):continue
            xy=np.array([tuple(map(float,p.split(','))) for p in n.get('d').split() if ',' in p])
            print(key,xy.min(0).round().astype(int),xy.max(0).round().astype(int),n.get('stroke-width','pen'))
    else:
        a=np.asarray(Image.open(path).convert('L'))
        for y in range(600,701,8):
            row=a[y,600:740]
            print(y,[(int(i+600),int(k+599)) for i,k in np.flatnonzero(np.diff(np.r_[False,row<175,False])).reshape(-1,2)])
