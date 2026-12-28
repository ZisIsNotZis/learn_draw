"""Native column sections of the dark lash and its neighbours."""
import cv2,sys
import numpy as np
for path in sys.argv[1:]:
    b,g,r=cv2.imread(path).astype(int).transpose(2,0,1)
    print(path)
    for threshold in (65,90):
        dark=(g<threshold)&(r<threshold)&(b<115)
        for start,end in ((610,661),(700,786)):
            def bands(x):
                return [(a,z-1) for a,z in (np.flatnonzero(np.diff(np.r_[False,dark[231:279,x],False])).reshape(-1,2)+231).tolist() if z-a>=2]
            print(threshold,[(x,bands(x)) for x in range(start,end,5)])
