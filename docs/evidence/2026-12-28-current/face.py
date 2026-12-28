"""Compare connected lit cheek area and widths, not skeletal size."""
import cv2
import numpy as np
import sys
for path in sys.argv[1:]:
    b,g,r=cv2.split(cv2.imread(path).astype(int)[180:390,540:830])
    for tolerance in (12,20):
        colour=np.stack((r,g,b),axis=2)
        mask=np.max(abs(colour-colour[155,145]),axis=2)<=tolerance
        _,labels,stats,_=cv2.connectedComponentsWithStats(mask.astype('uint8'))
        i=labels[155,145]
        x,y,w,h,area=map(int,stats[i])
        print(path,tolerance,(x+540,y+180,w,h),area,
              [int(sum(labels[j-180]==i)) for j in (260,285,310,335,360)])
