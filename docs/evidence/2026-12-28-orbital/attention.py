"""Measure visible negative space on either bank of the near iris.
Intervals are native colour evidence, not estimates of eyeball geometry.
"""
import cv2
import numpy as np
import sys

def runs(mask):
    return [(int(a),int(b)) for a,b in
            np.flatnonzero(np.diff(np.r_[False,mask,False])).reshape(-1,2)
            if b-a>2 and a>=690 and b<=790]

for file in sys.argv[1:]:
    b,g,r=cv2.split(cv2.imread(file).astype(int))
    white=(b>210)&(g>214)&(r>209)&(r-b<10)
    print(file)
    for y in range(260,296,5):
        print(y,runs(white[y]))
