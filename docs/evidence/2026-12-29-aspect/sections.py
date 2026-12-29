"""Report visible colour runs in native pixels. No semantic ownership implied."""
import sys
import numpy as np
from PIL import Image

def runs(mask, offset=0):
    edges = np.flatnonzero(np.diff(np.r_[False, mask, False]))
    return [(int(x)+offset,int(e)+offset-1) for x,e in edges.reshape(-1,2) if e-x>5]

for path in sys.argv[1:]:
    a = np.asarray(Image.open(path).convert('RGB'),int)
    print(path)
    for x in range(500,861,60):
        r,g,b = a[:400,x].T
        print('column',x,runs((r<80)&(g<95)&(b<140)))
    for y in (150,185,210,242,260,282,312,343,365,390,410,438):
        r,g,b = a[y,510:970].T
        print('row',y,runs((b>r+42)&(b>g+27)&(g<166),510))
