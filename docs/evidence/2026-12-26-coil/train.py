"""External check of the dark train crossing the two left detail panes."""
from itertools import groupby
import sys
from PIL import Image

for path in ['image.jpg',*sys.argv[1:]]:
    im = Image.open(path).convert('RGB')
    print(path)
    for y in (752,784,816,848,880,912,944):
        def cool(x):
            r,g,b=im.getpixel((x,y))
            return g<120 and b>g and g-r>26 and b-r>30
        print(y,[(v[0],v[-1]) for k,xs in groupby(range(340),cool)
                 if k and len(v:=list(xs))>=10])
