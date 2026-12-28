"""Measure native colour continuity at the forelock, sleeve and breeze."""
from itertools import groupby
from PIL import Image
import sys
def bands(points):
    for k,g in groupby(points,key=lambda p:p[1]):
        xs=[v for v,_ in g]
        if k and len(xs)>2:
            yield xs[0],xs[-1]
for file in sys.argv[1:]:
    print(file)
    im=Image.open(file).convert('RGB')
    for y in (510,550,590,620,655,690,720):
        print(y,list(bands((x,b>r+24 and b>g+13 and b>100)
             for x in range(865,1024) for r,g,b in [im.getpixel((x,y))])))
    for x in (100,160,240,320,400,480,520,560,600):
        print(x,'mint',next(bands((y,g>r+40 and b>r+20 and g>160)
             for y in range(290,560) for r,g,b in [im.getpixel((x,y))]),None),
             'blue',list(bands((y,b>r+30 and b>g+19 and b>100)
             for y in range(290,460) for r,g,b in [im.getpixel((x,y))])))
