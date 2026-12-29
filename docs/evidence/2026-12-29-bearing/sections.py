"""Sustained blue locks at eye, ear, shoulder and sleeve levels."""
from PIL import Image
from itertools import groupby
import sys
for file in sys.argv[1:]:
    image=Image.open(file).convert("RGB")
    for y in range(240,601,30):
        def blue(x):
            r,g,b=image.getpixel((x,y))
            return b-r>52 and b-g>23
        print(y,*[(row[0],row[-1]) for value,group in groupby(range(730,1024),blue)
                  if value and len(row:=list(group))>=4])
