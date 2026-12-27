"""Native sections across the sleeve and hair beside the cuff."""
import sys
import cv2
import numpy as np

def runs(mask):
    for i,j in np.flatnonzero(np.diff(np.r_[False,mask,False])).reshape(-1,2):
        if j-i>2 and j>850:
            yield f'{i}-{j}'

for path in ['image.jpg',*sys.argv[1:]]:
    b,g,r=cv2.split(cv2.imread(path).astype(int))
    brim=(g>135)&(g<180)&(b-g<28)&(b-r>60)
    hair=(b-g>30)&(b>126)&(r<100)
    dark=(g<90)&(b<135)&(r<100)
    cheek=(r>205)&(g>176)&(r-b>12)
    print(path)
    for y in range(580,781,20):
        print(y,*(' '.join(runs(m[y])) or '.' for m in (brim,hair,dark,cheek)),sep=' | ')
    # The reflected violet at the tip can fail the blue test.
    for y in (720,740,760,780,800):
        print(y,*['%02x%02x%02x'%(r[y,x],g[y,x],b[y,x]) for x in range(940,1024,10)])
