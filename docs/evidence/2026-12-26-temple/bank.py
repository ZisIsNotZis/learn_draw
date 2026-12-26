"""Colour intervals along the left side, then the field's own crossing heights."""
from itertools import groupby
from PIL import Image
from source.full import figure as f
import sys

bank=next(p for name,p,c in f.field() if name=='A-field-bank')
for path in ('image.jpg',sys.argv[1]):
    image=Image.open(path).convert('RGB')
    for x in (5,25,60,100,140):
        def blue(y):
            r,g,b=image.getpixel((x,y))
            return b-r>48 and g-r>45 and abs(b-g)<32 and g>120
        intervals=[(a[0],a[-1]) for k,g in groupby(range(705,905),blue)
                   if k and len(a:=list(g))>=3]
        crossings=sorted(round(f.HEIGHT-a.v-(b.v-a.v)*(x-a.u)/(b.u-a.u),1)
                         for a,b in zip(bank,bank[1:]+bank[:1])
                         if min(a.u,b.u)<=x<max(a.u,b.u))
        print(path,x,intervals,crossings if path!='image.jpg' else '')
