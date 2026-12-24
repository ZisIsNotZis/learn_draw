"""Check whether the light between the dark arcs is actually the cool underside."""
from itertools import groupby
from pathlib import Path
import sys
from PIL import Image

def runs(im,x,green):
    def kind(y):
        r,g,b=im.getpixel((x,y))
        if 35<=r<=70 and 55<=g<=green and 85<=b<=125 and b-g>=24:
            return 'navy'
        if g>165 and b>185 and g-r>15 and b-g>8:
            return 'blue'
        if r>=180 and g>=200:
            return 'pale'
    return [(k,q[0],q[-1]) for k,it in groupby(range(770,960),kind)
            if k and len(q:=list(it))>=5]

for file in [Path('image.jpg')]+[Path(sys.argv[1])/v/'check1/draft-fullres.png' for v in sys.argv[2:] or ['pairedge']]:
    im=Image.open(file).convert('RGB')
    print(file)
    for x in range(440,581,10):
        a,b=(runs(im,x,g) for g in (78,82))
        print(x,a,b if b!=a else '')
