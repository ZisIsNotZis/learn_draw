"""Measure dark blue runs where the near binding turns over the knee."""
from itertools import groupby
from PIL import Image
import sys
a=Image.open(sys.argv[1]).convert("RGB")
for x in (420,430,440,450,460,470,480,490):
    def navy(y):
        r,g,b=a.getpixel((x,y))
        return r<95 and g<96 and b>r+15
    print(x,[(run[0],run[-1]) for dark,ys in groupby(range(730,841),navy)
             if dark and len(run:=list(ys))>=2])
