"""Dark boundary pairs on the native study material only, never used to build."""
import cv2
import numpy as np
from itertools import groupby
import sys
im=cv2.imread(sys.argv[1])
assert im.shape==(1024,1024,3)
for limit in (140,160,180):
    for x in (630,670,675,680,685,700):
        ink=im[670:735,x].mean(axis=1)<limit
        spans=[(v[0],v[-1]) for dark,g in groupby(range(670,735),lambda y:ink[y-670])
               if dark for v in [list(g)]]
        print(limit,x,spans)
