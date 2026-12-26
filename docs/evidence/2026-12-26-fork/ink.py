"""Blue runs in the shoulder and cuff windows after ink and light."""
from PIL import Image
from itertools import groupby
import sys
for path in ['image.jpg',*sys.argv[1:]]:
    im = Image.open(path).convert('RGB')
    print(path)
    for row in (390,430,470,520,560,590,620,645,665,690,710,735,750,770,790):
        def blue(x):
            r,g,b=im.getpixel((x,row))
            return b-g>15 and b-r>25 and g<155
        print(row,[(r[0],r[-1]) for flag,xs in groupby(range(760,1024),blue)
                   if flag and len(r:=list(xs))>=2])
