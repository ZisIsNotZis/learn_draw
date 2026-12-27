"""Native horizontal slices through the near waist and hanging cloth."""
import cv2
import numpy as np
import sys

for path in ['image.jpg', *sys.argv[1:]]:
    a=cv2.imread(path).astype(int)
    assert a.shape==(1024,1024,3)
    print(path)
    for y in (610,670,700,730,750,760,780,800,820,840,860):
        b,g,r=a[y].T
        if y<780:
            # Report the intervals on either side of any dark internal line.
            mask=(r<140)&(g>145)&(b>155)
            lo,hi=715,900
        else:
            mask=(r>170)&(g>175)&(abs(b-r)<30)
            lo,hi=460,755
        runs=np.flatnonzero(np.diff(np.r_[False,mask,False])).reshape(-1,2)
        print(y,*(f'{i}-{j}' for i,j in runs if i<hi and j>lo and j-i>5))
