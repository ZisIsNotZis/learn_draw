"""Inspect transitions across the near orbit. Labels describe colours only."""
import sys
from PIL import Image
from itertools import groupby

def classify(rgb):
    r,g,b=rgb
    if max(rgb)<90:return 'K'
    if b>r+15:return 'B'
    if min(rgb)>226:return 'W'
    if g+40<r:return 'R'
    return '.'

for path in sys.argv[1:]:
    im=Image.open(path).convert('RGB')
    print(path)
    for x in range(700,791,5):
        runs=groupby(range(218,308),lambda y:classify(im.getpixel((x,y))))
        print(x,' '.join(f'{c}{yy[0]}-{yy[-1]}' for c,ys in runs if (yy:=list(ys)) and c!='.' and len(yy)>1))
