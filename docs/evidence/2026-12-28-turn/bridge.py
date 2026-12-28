"""Where do the light families first meet? Prefix scan by crop, never edit input."""
import cv2
import sys
import numpy as np
for path in sys.argv[1:]:
    b,g,r=cv2.split(cv2.imread(path).astype('float32'))
    print(path)
    for sigma in (2,4,8,12,16):
        mask=(r>176)&(g>170)&(b<r+11)&(abs(g-r)<30)
        light=(cv2.GaussianBlur(mask.astype('float32'),(0,0),sigma)>.5).astype('uint8')
        def joined(bottom):
            _,lab=cv2.connectedComponents(light[:bottom+1],connectivity=8)
            def mode(x,y):
                return np.bincount(lab[y-4:y+5,x-4:x+5].ravel()).argmax()
            a,c=mode(736,601),mode(850,740)
            return a!=0 and a==c
        low,high=743,1023
        if not joined(high):
            print(sigma,'separate')
            continue
        while high-low>1:
            mid=(low+high)//2
            if joined(mid): high=mid
            else: low=mid
        print(sigma,'first joined by',high, 'light runs',
              [(int(a),int(b-1)) for a,b in np.flatnonzero(np.diff(
                  np.r_[0,light[high],0])).reshape(-1,2) if a<900 and b>700])
