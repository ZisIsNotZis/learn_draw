"""Measure blue fabric and navy border spans after lighting; coordinates inclusive."""
from PIL import Image
from itertools import groupby
import sys
for file in sys.argv[1:]:
    im=Image.open(file).convert('RGB')
    def key(x):
        r,g,b=im.getpixel((x,y))
        if g<125:return 'N'
        if b-r>33:return 'B'
        return '-'
    print(file)
    for y in (728,740,752,764,776,812,848,872,896,920,932):
        print(y,*[f'{k}{v[0]}–{v[-1]}' for k,u in groupby(range(580,790),key)
                  if k!='-' and len(v:=list(u))>4])
