"""Separate pale runs around the near eye and check ownership along a section."""
import sys
from pathlib import Path
import cv2
import numpy as np
import xml.etree.ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-screens'))
from spans import slices
for path in sys.argv[1:3]:
    rgb=cv2.imread(path)[:,:,::-1].astype(int)[235:310,685:790]
    r,g,b=rgb.transpose(2,0,1)
    for gap in (15,20):
        pale=(r>220)&(g>210)&(b>210)&(abs(r-b)<=gap)
        _,_,stats,_=cv2.connectedComponentsWithStats(pale.astype('uint8'),connectivity=8)
        print(path,gap,[(int(x+685),int(y+235),int(w),int(h),int(k))
                         for x,y,w,h,k in stats[1:] if k>70])
        print('row 275',[(int(a[0]),int(a[-1])) for x in [np.flatnonzero(pale[40])+685]
                        for a in np.split(x,np.flatnonzero(np.diff(x)>1)+1) if len(a)])
for node in ET.parse(sys.argv[3]).iter():
    if 'data-part' not in node.attrib: continue
    for a,b in slices(node,1)[275]:
        if a<779 and b>697:
            print(node.get('data-part'),round(a,2),round(b,2))
