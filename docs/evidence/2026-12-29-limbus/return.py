"""Native rose sections and extent. Colour evidence only, including mixed edges."""
import numpy as np
from PIL import Image
import sys
for path in sys.argv[1:]:
    print(path)
    a=np.asarray(Image.open(path).convert('RGB'),int)
    for lo,hi in ((618,657),(700,775)):
        r,g,b=a[255:310,lo:hi].transpose(2,0,1)
        y,x=np.where((b>g+12)&(g<175)&(r>160)&(r>b+28))
        print(lo,'area',len(x),'bottom',max(y)+255)
        for row in (275,285,291,295,299):
            xs=x[y==row-255]+lo
            print(row,(int(min(xs)),int(max(xs))) if len(xs) else '-')
