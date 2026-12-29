"""Separate cool returns from lower highlights and report scleral distribution."""
from PIL import Image
import cv2
import numpy as np
import sys
for path in sys.argv[1:]:
    a=np.asarray(Image.open(path).convert('RGB'),int)
    print(path)
    for x0,x1 in [(700,716),(716,744),(744,775)]:
        r,g,b=a[251:315,x0:x1].transpose(2,0,1)
        y,x=np.where((r>210)&(g>195)&(b>r-11)&(b>g))
        print(x0,len(y),np.percentile(y+251,[10,50,90]) if len(y) else '-')
    for lo in (226,235,245):
        mask=a[250:302,618:777].min(2)>lo
        _,_,s,_=cv2.connectedComponentsWithStats(mask.astype('uint8'))
        print(lo,[(x+618,y+250,w,h,n) for x,y,w,h,n in s[1:].tolist() if 3<=n<=55])
