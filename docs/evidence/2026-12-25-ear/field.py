"""What occupies the teacher rays of the study's exposed warm face?"""
import sys
import cv2
import numpy as np
ref,study=[cv2.imread(path)[:,:,::-1].astype(int) for path in sys.argv[1:]]
r,g,b=study.transpose(2,0,1)
_,mask=cv2.connectedComponents(((r>200)&(g>175)&(r>b+10)&(g>b)).astype('uint8'))
y,x=np.indices(mask.shape)
for lo,hi in ((180,226),(226,250),(250,300)):
    for left,right in ((600,660),(660,720),(720,800)):
        q=ref[(mask==mask[320,680])&(y>=lo)&(y<hi)&(x>=left)&(x<right)]
        if not len(q): continue
        r,g,b=q.T
        print("pale",sum((r>220)&(g>210)&(b>210)&(abs(r-b)<=10)),lo,left,len(q),np.median(q,axis=0),'blue',sum(b>r+40),
              'rose',sum((r>g+20)&(b>g+5)&(r>b)),'cream',sum((r>200)&(g>175)&(r>b+10)&(g>b)))
