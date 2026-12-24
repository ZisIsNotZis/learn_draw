"""Locate the pale return inside the lower hem, away from the knee screen."""
from itertools import groupby
from PIL import Image
import sys
def intervals(row):
    return [(r[0],r[-1]) for yes,items in groupby(range(480,641),row)
            if yes and len(r:=list(items))>=4]
for path in sys.argv[1:]:
    im=Image.open(path).convert("RGB")
    print(path)
    for y in (875,885,895,905,915,925,935,945):
        def blue(x):
            r,g,b=im.getpixel((x,y))
            return b-r>30 and g>125 and r>95 and b>g
        print(y,intervals(blue))
