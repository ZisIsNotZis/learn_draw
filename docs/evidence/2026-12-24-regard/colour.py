"""Locate contiguous colour accents inside each eye, never part of a build."""
import sys
import cv2
import numpy as np
for path in sys.argv[1:]:
    print(path)
    rgb=cv2.imread(path)[:,:,::-1].astype(np.int16)
    for left,right in ((616,655),(712,755)):
        r,g,b=rgb[250:305,left:right].transpose(2,0,1)
        def centre(mask):
            _,_,stats,centres=cv2.connectedComponentsWithStats(mask.astype(np.uint8),connectivity=8)
            i=1+np.argmax(stats[1:,cv2.CC_STAT_AREA])
            return int(stats[i,cv2.CC_STAT_AREA]),centres[i]+(left,250)
        for threshold in (10,15,20):
            n,green=centre((g>r+threshold)&(g>b+threshold))
            m,pink=centre((r>g+2*threshold)&(r>b)&(b>g+10))
            k,white=centre((r>240)&(g>240)&(b>240))
            print(left,threshold,n,green.round(1),m,pink.round(1),k,white.round(1),
                  "green vs pink",(green-pink).round(1))
