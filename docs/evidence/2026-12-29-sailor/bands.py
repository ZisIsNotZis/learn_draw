"""Broad clothing spans; do not infer ownership from colours."""
from PIL import Image
from itertools import groupby
import sys
for path in sys.argv[1:]:
    im=Image.open(path).convert('RGB')
    print(path)
    for y in (420,450,470,500,530,560,590,620,650,680,710):
        def dye(x):
            r,g,b=im.getpixel((x,y))
            if r>185 and g>185 and b>175:return 'w'
            if r-g>70 and b-g>18:return 'r'
            if b>r+13 and g<96:return 'n'
            if b>r+35 and g>140 and g<211 and b>g+4:return 'b'
        print(y,*[f'{key}{row[0]}-{row[-1]}' for key,xs in groupby(range(520,950),dye) if key and len(row:=list(xs))>=6])
