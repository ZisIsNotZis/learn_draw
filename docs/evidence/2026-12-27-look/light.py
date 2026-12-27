"""Measure the two eye openings and lower-face marks in native checks."""
import sys
import cv2
import numpy as np
for file in sys.argv[1:]:
    im = cv2.imread(file)[:,:,::-1].astype(int)
    print(file)
    for l,h in ((616,656),(700,780)):
        r,g,b=im[210:307,l:h].T.swapaxes(1,2)
        for label,mask in (
            ('dark', (r+g+b<245)&(r<90)),
            ('rose',(r-g>48)&(b-g>12)&(g<177)),
            ('white',(b>210)&(g>214)&(r>209)&(r-b<10)),
            ('blue',(b-r>40)&(b>120)&(b-g>26)),
            ('green',(g>r+10)&(g>b+8))):
            if label!='dark': mask[:44]=False
            _,_,stats,centres=cv2.connectedComponentsWithStats(mask.astype('uint8'))
            print(l,label,*[(x+l,y+210,w,h,n) for x,y,w,h,n in stats[1:].tolist() if n>9][:6])
    for x,y in ((660,318),(682,353)):
        gray=im[y-7:y+8,x-11:x+12].mean(axis=2)
        j,i=np.where(gray<180)
        if len(i): print(x,len(i),i.min()+x-11,i.max()+x-11,j.min()+y-7,j.max()+y-7)
