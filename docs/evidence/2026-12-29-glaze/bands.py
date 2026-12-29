"""Coarse native colour intervals. Hair can enter the blue band."""
from PIL import Image
from itertools import groupby
import sys
for file in sys.argv[1:]:
    print(file)
    im=Image.open(file).convert('RGB')
    for y in range(244,303,5):
        def band(x):
            r,g,b=im.getpixel((x,y))
            if max(r,g,b)<92:return 'K'
            if b>r+35 and b>g+22:return 'B'
            if r>g+44 and b>g+10:return 'R'
            if g>r+12 and g>b+4:return 'P'
            if min(r,g,b)>210 and b>r-7:return 'W'
            return '.'
        print(y,*[k+str(a[0])+'-'+str(a[-1]) for x,X in [(610,660),(696,786)] for k,g in groupby(range(x,X),band) if len(a:=list(g))>=3 and k!='.'])
