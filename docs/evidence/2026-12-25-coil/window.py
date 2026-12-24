"""Look for a light channel between blue runs, independent of generated parts."""
from itertools import groupby
from PIL import Image
import sys
for file in sys.argv[1:]:
    image=Image.open(file).convert("RGB")
    for y in (305,310,315,320,325,330,335,350,370,385):
        def blue(x):
            r,g,b=image.getpixel((x,y))
            return b-r>62 and b-g>23 and b>110
        print(file,y,[(q[0],q[-1]) for k,g in groupby(range(700,805),blue)
                      if k and len(q:=list(g))>=2])
    for x,y in ((750,315),(757,315),(765,315),(752,320),(761,320)):
        print(x,y,image.getpixel((x,y)))
    # Keep connectivity separate from hue. A warm island may be shadowed
    # skin or a reflected colour; the threshold alone does not identify it.
    import cv2
    import numpy as np
    red=np.asarray(image)[:,:,0]
    for cutoff in (160,180,200):
        count,labels,stats,centres=cv2.connectedComponentsWithStats(
            (red>cutoff).astype('uint8'),connectivity=8)
        for label,(x,y,w,h,area) in enumerate(stats[1:],1):
            if 730<=x<=770 and 286<=y<335 and area>10:
                print('island',cutoff,x,y,w,h,area,
                      np.median(np.asarray(image)[labels==label],axis=0).tolist())
