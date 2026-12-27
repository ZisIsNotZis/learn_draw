"""Locate blue locks and the field between them in native colour."""
import sys
import cv2
import numpy as np
for file in sys.argv[1:]:
    print(file)
    im=cv2.imread(file)[:,:,::-1].astype(int)
    for y in (320,330,340,350,360,370,380):
        r,g,b=im[y].T
        hair=(b-r>45)&(b-g>22)&(r<130)
        cuts=np.flatnonzero(np.diff(np.r_[False,hair,False])).reshape(-1,2)
        print(y,*[(int(a),int(q)) for a,q in cuts if q>530 and a<665 and q-a>2])
