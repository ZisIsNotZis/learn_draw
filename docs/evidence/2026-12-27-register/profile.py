"""Native horizontal sections through the sky, brim, hair and cheek."""
import sys
import cv2
import numpy as np

def runs(mask):
    for i,j in np.flatnonzero(np.diff(np.r_[False,mask,False])).reshape(-1,2):
        if j-i>4 and j>410:
            yield f'{i}-{j}'

for path in ['image.jpg',*sys.argv[1:]]:
    b,g,r=cv2.split(cv2.imread(path).astype(int))
    brim=(g>135)&(g<180)&(b-g<28)&(b-r>60)
    hair=(b-g>30)&(b>126)&(r<100)
    dark=(g<90)&(b<135)&(r<100)
    cheek=(r>205)&(g>176)&(r-b>12)
    print(path)
    for y in (40,80,120,160,200,240,280,320,360,400,440,480,520,560,600,640,680,720):
        print(y,*(' '.join(runs(m[y])) or '.' for m in (brim,hair,dark,cheek)),sep=' | ')
