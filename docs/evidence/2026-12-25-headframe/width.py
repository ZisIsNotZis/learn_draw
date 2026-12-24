"""Bracket the exposed cheek span using long runs of warm light skin."""
from pathlib import Path
from itertools import groupby
import sys
from PIL import Image
for path in [Path("image.jpg")]+[Path(sys.argv[1])/v/'check1/draft-fullres.png' for v in ('winglap','azimuth','incline','oblique')]:
    im=Image.open(path).convert('RGB')
    print(path)
    for y in (285,305,325,345,365):
        def skin(x):
            r,g,b=im.getpixel((x,y))
            return r>200 and g>150 and r>b+12 and r>g
        spans=[]
        for warm,group in groupby(range(560,825),skin):
            xs=list(group)
            if warm and len(xs)>=5: spans.append((xs[0],xs[-1]))
        print(y,spans)
