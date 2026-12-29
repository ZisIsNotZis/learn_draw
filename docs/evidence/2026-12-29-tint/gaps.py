"""Visible cool, rose, or green runs across the trailing ribbons."""
from PIL import Image
from itertools import groupby
import sys

for file in sys.argv[1:]:
    im=Image.open(file).convert('RGB')
    def hue(x):
        r,g,b=im.getpixel((x,y))
        return 'B' if b>g+24 else 'R' if r>g+50 else 'G' if g>r+50 else '-'
    for y in range(530,701,10):
        print(y,*[f'{k}{xs[0]}-{xs[-1]}' for k,g in groupby(range(420,660),hue)
                  if len(xs:=list(g))>=4 and k!='-'])
