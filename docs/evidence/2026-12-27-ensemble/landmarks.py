"""Estimate scale from independent colour landmarks in native images."""
import cv2
import numpy as np
from math import dist,atan2,degrees
import sys
for file in sys.argv[1:]:
    r,g,b=cv2.imread(file)[:,:,::-1].astype(int).transpose(2,0,1)
    def island(window,mask):
        x,y,w,h=window
        _,labels,stats,centres=cv2.connectedComponentsWithStats(mask[y:y+h,x:x+w].astype('uint8'))
        i=1+np.argmax(stats[1:,4])
        return tuple(centres[i]+(x,y)),stats[i,4]
    pupil=(g>r+10)&(g>b+8)
    left,_=island((615,254,45,50),pupil)
    right,_=island((700,254,80,50),pupil)
    bow,_=island((605,442,175,96),(r-g>60)&(b-g>8))
    cuff,_=island((825,580,105,82),(r<92)&(g<107)&(b-r>24)&(b<137))
    pale=(r>180)&(g>180)&(b>150)&(abs(r-g)<26)
    wrist,_=island((780,814,73,28),pale)
    def fmt(p): return tuple(round(float(x),1) for x in p)
    print(file)
    print('pupils bow cuff wrist',*map(fmt,(left,right,bow,cuff,wrist)))
    print('spans',fmt((dist(left,right),dist(right,bow),dist(bow,cuff),dist(cuff,wrist))))
    print('angles',fmt(degrees(atan2(q[1]-p[1],q[0]-p[0])) for p,q in
                       ((left,right),(right,bow),(bow,cuff),(cuff,wrist))))
    for x,w in ((616,40),(700,80)):
        print('white',x,int(((b>210)&(g>214)&(r>209)&(r-b<10))[254:305,x:x+w].sum()))
