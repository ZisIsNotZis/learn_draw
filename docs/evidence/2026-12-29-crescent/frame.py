"""Colour landmarks on the brim and below it, away from the face."""
from itertools import groupby
from PIL import Image
import sys
for file in sys.argv[1:]:
    im=Image.open(file).convert('RGB')
    print(file)
    def family(x,y):
        r,g,b=im.getpixel((x,y))
        if b-r>50 and g-r>38 and b-g<22: return 'teal'
        if b-r>28 and g<90 and r<85: return 'navy'
        if b-r>55 and b-g>22: return 'blue'
        if r-g>37 and r>b+18: return 'pink'
    for x in (480,550,590,605,665,790,825,900,960):
        print(x,*[(k,row[0],row[-1]) for k,v in groupby(range(465),lambda y:family(x,y))
                  if k and len(row:=list(v))>=8])
