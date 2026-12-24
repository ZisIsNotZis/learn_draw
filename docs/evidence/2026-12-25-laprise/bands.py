"""Separate dark trim and train colour families in diagnostic windows."""
from PIL import Image
from itertools import groupby
import sys

for path in ['image.jpg',*sys.argv[1:]]:
    im=Image.open(path).convert('RGB')
    for split in (26,32):
        print(path,split)
        def family(x):
            r,g,b=im.getpixel((x,y))
            if g<120 and b-r>30 and b>g:
                return 'train' if g-r>split else 'trim'
        for y in (760,780,800,820,840,860):
            runs=[(k,a[0],a[-1]) for k,v in groupby(range(380,815),family)
                  if k and len(a:=list(v))>=5]
            print(y,runs)
        for x in (710,730,750,770):
            def trim(y):
                r,g,b=im.getpixel((x,y))
                return g<120 and b-r>30 and b>g and g-r<=split
            runs=[(a[0],a[-1]) for k,v in groupby(range(740,935),trim)
                  if k and len(a:=list(v))>=4]
            print('column',x,runs)
