"""Compare broad blue intervals beside the sleeve with the two hair guides."""
from itertools import groupby
from pathlib import Path
from PIL import Image
from source.full import figure as f
import sys

parts = f.build()['parts']
def section(name,y):
    xs = []
    for row,other in zip(parts[name].grid,parts[name].grid[1:]):
        for end in (0,-1):
            a,b,_ = row[end]
            c,d,_ = other[end]
            if min(b,d)<=y<max(b,d):
                xs.append(round(a+(c-a)*(y-b)/(d-b)))
    return sorted(xs)

images = [Image.open(path).convert('RGB') for path in ('image.jpg',Path(sys.argv[1])/'check1/draft-fullres.png')]
for y in (505,535,575,610,640,660,690,715,735,755,775,795,815,835):
    def runs(im):
        def blue(x):
            r,g,b = im.getpixel((x,y))
            return b-r>35 and b-g>13 and b>95 and r<130
        return [(q[0],q[-1]) for k,a in groupby(range(840,1024),blue)
                if k and len(q:=list(a))>=3]
    print(y,*map(runs,images),*(section('A-hair-'+name,f.HEIGHT-y-.5)
          for name in ('fall-right','fall-right-shade','underlock')))
