"""Report cool intervals, including possible hair and cloth, without classifying them."""
from itertools import groupby
from PIL import Image
import sys

for path in sys.argv[1:]:
    im = Image.open(path).convert('RGB')
    print(path)
    for y in range(620,741,30):
        def cool(x):
            r,g,b = im.getpixel((x,y))
            return g-r > 40
        for match, group in groupby(range(700,1024),cool):
            xs = list(group)
            if match and len(xs)>4:
                print(y, xs[0], xs[-1], im.getpixel((xs[len(xs)//2],y)))
