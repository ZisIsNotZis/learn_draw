"""Find exposed light skin in the reported brow pane and bound the whole intervention."""
import cv2
import numpy as np
import sys
images=[]
for path in sys.argv[1:]:
    im=cv2.imread(path)
    images.append(im)
    b,g,r=im[192:256,704:768].astype(int).transpose(2,0,1)
    bright=(r>200)&(g>200)&(b>205)
    _,_,stats,_=cv2.connectedComponentsWithStats(bright.astype('uint8'))
    print(path,bright.sum(),max(stats[1:,4],default=0))
if len(images)==3:
    y,x=np.nonzero(np.any(images[1]!=images[2],axis=2))
    print('change',len(y),x.min(),x.max(),y.min(),y.max())
    y,x=np.nonzero(np.abs(images[1].astype(int)-images[2]).max(axis=2)>1)
    print('above one channel step',len(y),y.min(),y.max())
