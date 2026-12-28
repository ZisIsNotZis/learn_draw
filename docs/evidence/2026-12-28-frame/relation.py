"""Compare the centreline with the eye colours and warm cheek, in native image coordinates."""
import cv2
import numpy as np
import sys

def islands(mask,box):
    x,y,a,b=box
    _,_,s,c=cv2.connectedComponentsWithStats(mask[y:b,x:a].astype('uint8'))
    return sorted([(n,u+x,v+y,w,h) for (_,_,w,h,n),(u,v) in zip(s[1:],c[1:])],reverse=True)

for path in sys.argv[1:]:
    b,g,r=cv2.split(cv2.imread(path).astype('float32'))
    print(path)
    for cutoff in (8,14):
        for box in [(616,254,656,306),(700,254,780,306)]:
            pupil=islands((g>r+cutoff)&(g>b+cutoff),box)[0]
            rose=islands((r>g+4*cutoff)&(b>g+cutoff)&(g<177),box)[0]
            white=islands((b>210)&(g>214)&(r>209)&(r-b<cutoff),box)
            print(box[0],cutoff,'green minus rose',np.round(np.subtract(pupil[1:3],rose[1:3]),1),
                  'white',[(int(n),round(float(x)),round(float(y)),int(h)) for n,x,y,w,h in white if n>60])
    for y in (304,314,324,334,344,354):
        # Span the face across short ink interruptions, ignoring detached warm patches.
        xs=np.where((r[y]>175)&(r[y]>b[y]+4)&(r[y]>g[y]+5))[0]
        for run in np.split(xs,np.flatnonzero(np.diff(xs)>6)+1):
            if len(run) and run[0]<680<run[-1]:
                print(y,run[0],run[-1],(run[0]+run[-1])/2)
