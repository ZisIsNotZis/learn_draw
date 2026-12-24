"""Locate the broad exposed forearm in fixed scan lines, outside the renderer."""
from PIL import Image
from itertools import groupby
import sys
a=Image.open(sys.argv[1]).convert('RGB')
for y in (646,660,670,680,700,730,760,790,815,830,840,850,860,875,890,900,910):
    def skin(x):
        r,g,b=a.getpixel((x,y))
        return min(r,g,b)>170 and r+18>g and r+4>b and g>b+3
    runs=[list(row) for k,row in groupby(range(760,960),skin) if k]
    print(y,[(v[0],v[-1]) for v in runs if len(v)>=5])
