"""Native sections across the far sleeve, opening and near fall. No inference of ownership."""
import cv2
import numpy as np
import sys
for path in sys.argv[1:]:
    print(path)
    im=cv2.imread(path).astype(int)
    for y in range(575,731,5):
        b,g,r=im[y,550:730].T
        # A dark valley must stand out from at least one adjacent pixel.
        l=(r+2*g+b)/4
        minima=np.where((l<185)&(l<np.roll(l,1))&(l<=np.roll(l,-1)))[0]
        print(y,*[i+550 for i in minima if 0<i<len(l)-1 and l[i]+22<max(l[max(0,i-2):i+3])])
    for y in range(605,676,10):
        b,g,r=im[y,630:690].T
        navy=(r<90)&(b>r+20)&(g<108)
        print('navy',y,*[(int(630+i),int(630+j)) for i,j in
                         np.flatnonzero(np.diff(np.r_[False,navy,False])).reshape(-1,2) if j-i>=4])
