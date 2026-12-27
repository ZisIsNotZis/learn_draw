"""Sample dark lash runs and warm cheek openings. No generated output."""
import cv2
import numpy as np
import sys

def runs(mask):
    edges=np.flatnonzero(np.diff(np.r_[0,mask,0]))
    return list(zip(edges[::2].tolist(),edges[1::2].tolist()))

for file in sys.argv[1:]:
    r,g,b=cv2.imread(file).astype(int).T[::-1]
    print(file)
    for left,right in ((618,656),(704,780)):
        for x in range(left,right,5):
            mask=(r[x]<90)&(r[x]+g[x]+b[x]<245)
            print(x,[(a,b) for a,b in runs(mask) if b>240 and a<305])
    for y in (280,300,320,340,360,375):
        print(y,[(a,b) for a,b in runs((r[:,y]>195)&(r[:,y]>b[:,y]+10)&(g[:,y]>165)) if b>595 and a<810 and b-a>=4])
