"""Locate banks in the teaching image and exported plates. Never used by the drawing."""
from itertools import groupby
from PIL import Image
import sys

def material(pixel):
    r,g,b=pixel
    if g<103 and b<135:
        return 'dark'
    if b>155 and g-r>20 and b-g>5:
        return 'blue'
    if r>182 and g>195 and b>175:
        return 'light'
    return 'other'

for path in sys.argv[1:]:
    image=Image.open(path).convert('RGB')
    print(path)
    for x in (450,680,700,710,720,730,740,750,765):
        print(x,*[f'{key} {run[0]}-{run[-1]}' for key,rows in
                  groupby(range(735,961),lambda y:material(image.getpixel((x,y))))
                  if len(run:=list(rows))>=4])
