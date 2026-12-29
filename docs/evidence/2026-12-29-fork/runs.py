"""Visible cool blue banks, separate from ownership and light."""
from PIL import Image
from itertools import groupby
import sys
for path in sys.argv[1:]:
    im=Image.open(path).convert('RGB')
    print(path)
    for y in range(580,941,20):
        def blue(x):
            r,g,b=im.getpixel((x,y))
            return b>g+10 and b>r+10 and 110<b<200
        print(y,*[(a[0],a[-1]) for k,g in groupby(range(880,1024),blue) if k and len(a:=list(g))>=4])
