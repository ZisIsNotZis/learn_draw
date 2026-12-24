"""Locate bright connected patches near the pupils. Some belong to the sclera."""
import sys
import cv2
import numpy as np

for src in sys.argv[1:]:
    print(src)
    im=cv2.imread(src)
    for x,end in [(618,655),(713,758)]:
        values=im[250:303,x:end].min(axis=2)
        for threshold in (220,230,240):
            mask=(values>threshold).astype(np.uint8)
            _,_,stats,centres=cv2.connectedComponentsWithStats(mask,connectivity=8)
            print(x,threshold,[(tuple(map(int,np.rint(p+(x,250)))),int(a[-1]))
                               for a,p in zip(stats[1:],centres[1:]) if a[-1]>2])
