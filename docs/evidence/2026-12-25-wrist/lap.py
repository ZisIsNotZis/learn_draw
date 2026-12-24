"""Probe sustained dark cool runs on the lap, including the effect of overlays."""
from itertools import groupby
from PIL import Image
import sys

for name in ('image.jpg',sys.argv[1]):
    im=Image.open(name).convert('RGB')
    for cap in (125,150):
        print(name,cap)
        for y in (780,820,860,900,940,980):
            def cool(x):
                r,g,b=im.getpixel((x,y))
                return max(r,g)<cap and b>r+20 and b>=g
            spans=[(xs[0],xs[-1]) for yes,row in groupby(range(960),cool)
                   if yes and len(xs:=list(row))>=24]
            print(y,spans)
