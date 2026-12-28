"""Native positions where the wind, light ground and mint wave part."""
from PIL import Image
from itertools import groupby
import sys
def key(c):
    r,g,b=c
    if max(c)-min(c)<32 and min(c)>165:return 'p'
    if g-r>32 and b-r>18 and g>168:return 'm'
    if b-r>36 and b-g>17:return 'b'
    if r>g+20 and b>g+12:return 'r'
    return '-'
for path in sys.argv[1:]:
    image=Image.open(path).convert('RGB')
    for x in (25,75,125,175,225,275,325,425,500,550,600):
        print(x,*[f'{k}{a[0]}-{a[-1]}' for k,j in groupby(range(155,800),lambda y:key(image.getpixel((x,y)))) if len(a:=list(j))>=6 and k!='-'])
