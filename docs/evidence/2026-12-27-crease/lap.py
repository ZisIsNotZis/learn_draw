"""Read broad colour changes independently of thin crease and outline ink."""
import cv2
import numpy as np
import sys
for path in sys.argv[1:]:
    im=cv2.imread(path)[:,:,::-1].astype(int)
    print(path)
    for y in (720,735,750,765,780,800,820,840,860,880,900,920,940,960):
        r,g,b=im[y].T
        label=np.select([r>g+20,g<115,(b>r+22)&(g>r+12),(g>150)&(r>150)],['rose','navy','blue','cream'],'other')
        cuts=np.r_[0,np.where(label[1:]!=label[:-1])[0]+1,1024]
        print(y,*[f'{label[a]}{a}-{q}' for a,q in zip(cuts,cuts[1:]) if a<790 and q>390 and q-a>=6])
