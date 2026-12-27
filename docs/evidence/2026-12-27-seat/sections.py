"""Native torso voids and folds between cuffs. Thresholds describe colour families."""
import sys
import cv2
import numpy as np
for path in sys.argv[1:]:
    im=cv2.imread(path).astype(int)
    print(path)
    for y in (420,445,470,500,530,560,590,610,630,650,675,690,710,730,750,790,820,860):
        b,g,r=im[y].T
        masks={'P':(r>167)&(g>172)&(abs(b-r)<35),'T':(r<150)&(g>145)&(b>150),'N':(r<100)&(g<120)&(b<160)}
        print(y,*[k+str(i)+'-'+str(j) for k,m in masks.items()
                  for i,j in np.flatnonzero(np.diff(np.r_[False,m,False])).reshape(-1,2)
                  if i<920 and j>535 and j-i>6])
