"""Test whether both cuffs are followed by the same shadow and light families."""
import sys
import cv2
import numpy as np

for path in sys.argv[1:]:
    im=cv2.imread(path)[:,:,::-1].astype(int)
    print(path)
    for x,y in ((597,590),(597,630),(593,680),(580,705),
                (652,630),(680,675),(891,615),(892,652),(892,680),
                (805,820),(830,862)):
        patch=im[y-2:y+3,x-2:x+3]
        print(x,y,*np.median(patch,axis=(0,1)).astype(int))
