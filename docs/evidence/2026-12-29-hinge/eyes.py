"""Extent of chromatic eye material across both banks, not nominal eye size."""
import sys
import numpy as np
from PIL import Image
for file in sys.argv[1:]:
    a=np.asarray(Image.open(file).convert('RGB'),int)
    print(file)
    for x0,x1 in ((620,660),(696,780)):
        r,g,b=a[263:298,x0:x1].transpose(2,0,1)
        for name,m in [('pale',(r>210)&(g>195)&(b>r-11)&(b>g)),('rose',(r>160)&(g<174)&(b>g+12)&(r>b+28))]:
            cols=np.where(m.sum(axis=0)>=4)[0]+x0
            print(x0,name,[(v[0].item(),v[-1].item()) for v in np.split(cols,np.where(np.diff(cols)>1)[0]+1) if len(v)>=2])
