"""Reference-only audit of the sight check, never imported by the drawing."""
import cv2
import numpy as np

# Keep the hue test of the historical m4e self-check, sampled on the reference.
b,g,r=cv2.split(cv2.imread('image.jpg').astype(np.int16))
for n in (15,20,25,30):
    mask=(abs(b-193)<n)&(abs(g-204)<n)&(abs(r-125)<n)&(g>r+40)
    _,labels,stats,_=cv2.connectedComponentsWithStats(mask.astype('uint8'),8)
    index=1+np.argmax(stats[1:,cv2.CC_STAT_AREA])
    x,y,width,height,area=stats[index]
    tip=np.where(labels[:,x+width-1]==index)[0]
    print(n,x,x+width-1,tip.min(),tip.max(),area)
