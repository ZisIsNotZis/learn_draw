"""Vertical sections through the field and transmitted light at native scale."""
import sys
from PIL import Image
from itertools import groupby
for path in sys.argv[1:]:
    print(path)
    im=Image.open(path).convert('RGB')
    for x in (12,60,110,160,210,250,300,350,400,450,500,550,600):
        def color(y):
            r,g,b=im.getpixel((x,y))
            if r>g+34 and b>g-18:return 'R'
            if g>r+39 and b>g+14:return 'B'
            if g>r+39:return 'G' if g>b+17 else 'M'
            if min(r,g,b)>215:return 'W'
            return '-'
        print(x,*[k+str(a[0])+'-'+str(a[-1]) for k,g in groupby(range(150,1024),color)
                  if len(a:=list(g))>=5 and k!='-'])
