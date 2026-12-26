"""Separate the wind field boundary from its covering hair and the exposed arm."""
from itertools import groupby
from pathlib import Path
from PIL import Image
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-wind'))
from flow import f,span,rear

root = Path(sys.argv[1])
parts = f.build()['parts']
swell = next(p for name,p,c in f.field() if name=='A-field-swell')
images = [Image.open(file).convert('RGB') for file in ('image.jpg',root/'check1/draft-fullres.png')]
for row in (610,630,640,650,660,675,690,715):
    y = f.HEIGHT-row-.5
    edge = max(a.u+(b.u-a.u)*(y-a.v)/(b.v-a.v) for a,b in zip(swell,swell[1:]+swell[:1])
               if min(a.v,b.v)<=y<max(a.v,b.v))
    def mint(image):
        def is_field(x):
            r,g,b = image.getpixel((x,row))
            return r<145 and g>165 and abs(g-b)<30 and g-r>45
        return [(q[0],q[-1]) for k,a in groupby(range(900,1024),is_field)
                if k and len(q:=list(a))>=3]
    def section(*keys):
        hits = span([parts[k] for k in keys],y)
        return tuple(round(x,1) for x in hits) if hits else None
    print(row,round(edge,1),section(rear,rear+'-shade'),section(rear+'-rim'),
          section('A-arm'),*map(mint,images))
