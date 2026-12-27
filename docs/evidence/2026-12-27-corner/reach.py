"""Teacher colour sections vs visible skin material. Never imported by the renderer."""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
import cv2
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union
im=cv2.imread('image.jpg')[:,:,::-1].astype(int)
rows={y:[] for y in range(680,921,20)}
for node in ET.parse(sys.argv[1]).iter():
    part=node.get('data-part','')
    if not node.get('id','').startswith('fill-'): continue
    if part not in ('A-arm','A-hand','A-thumb') and not part.startswith('A-finger-'): continue
    spans=sections(node.get('d'))
    for y,row in rows.items(): row.extend(spans.get(y,[]))
for y,row in rows.items():
    mask=np.max(abs(im[y]-[216,223,205]),axis=1)<16
    runs=np.flatnonzero(np.diff(np.r_[False,mask,False])).reshape(-1,2)
    print(y,[(int(a),int(b)) for a,b in runs if a>=780 and b-a>=3],
          [(round(a),round(b)) for a,b in union(row) if b-a>=1])
