"""Native camera colours. Half-open spans are not object labels."""
import cv2
import numpy as np
import sys

for file in sys.argv[1:]:
    print(file)
    im=cv2.imread(file)[:,:,::-1].astype(int)
    for y in (680,700,720,740,760,790,810,840,860,880,900,920,940,960,980,1000,1020):
        r,g,b=im[y].T
        print(y,*[name+str(i)+'-'+str(j)
                  for name,m in [('P',(r>200)&(g>181)&(b>179)&(r>=b-10)),
                                 ('R',(r>180)&(r-g>38)&(r-b>30)),
                                 ('G',(g>r+50)&(g>b+10)&(r<190)),
                                 ('C',(g>214)&(b>212)&(r<190)),
                                 ('B',(r<96)&(g>130)&(b>148)&(b-g<24))]
                  for i,j in np.flatnonzero(np.diff(np.r_[False,m,False])).reshape(-1,2)
                  if j-i>8 and (j>790 or (i<560 and name in ('P','R')))])
