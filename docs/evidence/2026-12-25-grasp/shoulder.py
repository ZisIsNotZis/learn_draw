"""Compare far-side colour runs with generated surface ownership, without naming teacher materials."""
import sys
from pathlib import Path
from itertools import groupby
from math import ceil
import xml.etree.ElementTree as ET
from PIL import Image

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-screens'))
from spans import slices

rows = {y:['sky']*1024 for y in range(440,761,10)}
for node in ET.parse(sys.argv[1]).getroot():
    name = node.get('data-part') or node.get('id','')
    if not (node.get('data-part') or name.startswith('A-field-')):
        continue
    for y,intervals in slices(node,1).items():
        if y in rows:
            for left,right in intervals:
                lo,hi = ceil(left-.5),ceil(right-.5)
                rows[y][lo:hi] = [name]*(hi-lo)
for y,row in rows.items():
    print(y,[(next(xs)[0],key) for key,xs in groupby(enumerate(row[500:655],500),lambda p:p[1])])

palette = dict(blue=(81,115,170),teal=(77,166,179))
for path in ('image.jpg',sys.argv[2]):
    im=Image.open(path).convert('RGB')
    for tol in (15,22):
        for y in range(620,761,10):
            def colour(x):
                rgb=im.getpixel((x,y))
                return next((k for k,c in palette.items() if max(abs(p-q) for p,q in zip(rgb,c))<tol),None)
            print(path,tol,y,[(k,a[0],a[-1]) for k,g in groupby(range(520,650),colour)
                              if k and len(a:=list(g))>4])
