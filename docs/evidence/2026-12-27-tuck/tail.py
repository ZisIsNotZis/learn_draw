"""Separate the free tail's pink face from its blue reverse beside the far sleeve."""
import sys
import numpy as np
import cv2
for filename in sys.argv[1:]:
    print(filename)
    im=cv2.imread(filename)[:,:,::-1].astype(int)
    for y in range(580,671,10):
        r,g,b=im[y].T
        print(y,end=' ')
        for name,mask in (('rose',(r-g>65)&(r>140)),('blue',(b-r>47)&(b-g>27)&(b>119))):
            cuts=np.flatnonzero(np.diff(np.r_[False,mask,False])).reshape(-1,2)
            print(name,*[(int(a),int(z)) for a,z in cuts if a<690 and z>525 and z-a>3],end=' ')
        print()
