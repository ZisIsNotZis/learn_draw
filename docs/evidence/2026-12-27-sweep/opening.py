"""Distinguish a broad navy facing from individual lines in the blouse opening."""
import cv2
import numpy as np
import sys
for path in sys.argv[1:]:
    im=cv2.imread(path)[:,:,::-1].astype(int)
    print(path)
    for y in range(600,681,10):
        r,g,b=im[y].T
        navy=(r<90)&(g<110)&(b>r+18)
        cuts=np.flatnonzero(np.diff(np.r_[False,navy,False])).reshape(-1,2)
        print(y,*[(int(a),int(q)) for a,q in cuts if q>615 and a<710 and q-a>2])
