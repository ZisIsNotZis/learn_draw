"""Check the colour evidence separately from the computed aperture geometry."""
from PIL import Image
from itertools import groupby
import sys
for file in sys.argv[1:]:
    im=Image.open(file).convert('RGB')
    print(file)
    for y in (265,275,285,295,300):
        for level in (205,212,220):
            groups=groupby(range(613,775),lambda x:min(im.getpixel((x,y)))>level)
            print('pale',y,level,[(a[0],a[-1]) for k,g in groups if k and len(a:=list(g))>2])
    for y in (288,292,296,298):
        for level in (130,145,160):
            groups=groupby(range(617,782),lambda x:max(im.getpixel((x,y)))<level)
            print('dark',y,level,[(a[0],a[-1]) for k,g in groups if k and (a:=list(g))])
