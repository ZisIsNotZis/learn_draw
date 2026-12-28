"""Locate any paint differences and distinguish seam artifacts from ink."""
import numpy as np
from PIL import Image
import sys
a,b=[np.asarray(Image.open(p).convert("RGB")).astype(int) for p in sys.argv[1:]]
diff=abs(a-b).max(2)
y,x=np.where(diff>0)
print('changed',len(x),'bounds',min(x),max(x),min(y),max(y),'peak',diff.max())
for row in (850,870,880,885,890,895,900):
    print(row,[(int(k),int(a[row,k,0]),int(b[row,k,0])) for k in np.flatnonzero(diff[row]>5)])
