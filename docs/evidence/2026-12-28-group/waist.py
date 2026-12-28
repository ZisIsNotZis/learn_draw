"""Where can a light path bypass the waistband? Compare native sections."""
import cv2
import numpy as np
from sys import argv

for name in argv[1:]:
    b,g,r=cv2.split(cv2.imread(name).astype('float32'))
    pale=(r>176)&(g>170)&(b<r+11)&(abs(g-r)<30)
    print(name)
    for s in (0,4):
        mask=cv2.GaussianBlur(pale.astype('float32'),(0,0),s)>.5 if s else pale
        _,lab=cv2.connectedComponents(mask.astype('uint8'),connectivity=4)
        shirt,lap=lab[601,736],lab[818,660]
        print(s,'joined',bool(shirt and shirt==lap))
        for y in (695,710,725,732,740,750):
            row=lab[y]
            runs=np.flatnonzero(np.diff(np.r_[False,row==shirt,False])).reshape(-1,2)
            print(y,[(int(a),int(b)) for a,b in runs if a<800 and b>540 and b-a>4])
