"""Audit the dependence of the sight check on the chosen interior pixel."""
import cv2
import numpy as np
rgb=cv2.imread("image.jpg")[:,:,::-1].astype(np.int16)
for y in (420,500):
    sample=rgb[y,100]
    for tolerance in (20,25):
        mask=(abs(rgb-sample)<=tolerance).all(axis=2)
        _,labels,stats,_=cv2.connectedComponentsWithStats(mask.astype("uint8"),connectivity=8)
        largest=1+np.argmax(stats[1:,cv2.CC_STAT_AREA])
        left,_,width,_,area=stats[largest]
        x=left+width-1
        rows=np.where(labels[:,x]==largest)[0]
        print(y,sample,tolerance,area,x,rows.min(),rows.max())
