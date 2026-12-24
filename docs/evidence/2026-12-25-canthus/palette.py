"""Check the two iris tones around the pupil, independently of the brow."""
import cv2
import sys
import numpy as np
for file in sys.argv[1:]:
    im=cv2.imread(file)[:,:,::-1].astype(int)
    print(file)
    for name in ('far','near'):
        left,right=(625,662) if name=='far' else (699,769)
        box=im[250:305,left:right]
        r,g,b=box.transpose(2,0,1)
        for gap in (25,35):
            for label,mask in [('cool',(b>r+gap)&(g>r+15)&(b>g)&(r<120)),
                               ('rose',(r>g+gap)&(b>g+10)&(r>b)&(r>160))]:
                n,ids,stats,centres=cv2.connectedComponentsWithStats(mask.astype('uint8'),connectivity=8)
                if n<2: continue
                i=1+stats[1:,4].argmax()
                print(name,label,gap,stats[i,4],(centres[i]+[left,250]).round(1),np.median(box[ids==i],axis=0))
