"""External teacher study only. Measure chromatic islands, not gaze direction."""
import cv2
import numpy as np
from math import degrees, atan2, dist

b,g,r=cv2.split(cv2.imread('image.jpg').astype(np.int16))
green=g-np.maximum(r,b)
for excess in (10,15,20,25):
    centres=[]
    for x in (610,700):
        mask=(green[250:305,x:x+50]>excess).astype(np.uint8)
        n,_,stats,c=cv2.connectedComponentsWithStats(mask,connectivity=8)
        assert n>1
        i=1+stats[1:,cv2.CC_STAT_AREA].argmax()
        centres.append(c[i]+(x,250))
    a,b=centres
    print(excess,a.round(2),b.round(2),round(dist(a,b),2),round(degrees(atan2(*(b-a)[::-1])),2))
