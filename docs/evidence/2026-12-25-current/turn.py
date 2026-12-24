"""Locate sustained runs of the green at the left turn, separate from the wash."""
from itertools import groupby
from PIL import Image
import sys

for path in sys.argv[1:]:
    im = Image.open(path).convert('RGB')
    print(path)
    for x in range(0,201,20):
        def green(y):
            rgb = im.getpixel((x,y))
            return all(abs(a-b)<10 for a,b in zip(rgb,(128,197,160)))
        print(x, [(run[0],run[-1]) for match,g in groupby(range(440,780),green)
                  if match and len(run:=list(g))>4])
