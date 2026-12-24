"""Compare the continuous skin field around the nose, excluding detached openings."""
import cv2
import numpy as np
import sys
for path in sys.argv[1:]:
    rgb=cv2.imread(path)[:,:,::-1].astype(np.int16)
    r,g,b=rgb.transpose(2,0,1)
    print(path)
    for cutoff,gap in ((185,10),(200,10),(215,10),(200,5),(200,15)):
        mask=(r>cutoff)&(g>cutoff-25)&(r>b+gap)&(g>b)
        _,labels,stats,_=cv2.connectedComponentsWithStats(mask.astype('uint8'),connectivity=8)
        face=labels[320,680]
        assert face
        print(cutoff,gap,stats[face])
        for y in range(250,380,10):
            x=np.flatnonzero(labels[y]==face)
            if len(x): print(y,x.min(),x.max(),len(x))
        for start,end in ((180,226),(226,250),(250,300),(300,350),(350,380)):
            print((start,end),int((labels[start:end]==face).sum()))
