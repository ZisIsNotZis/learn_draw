"""Cross sections of visible fills on either side of the temple junction, before ink."""
from pathlib import Path
from itertools import groupby
import sys
import json
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops
from hashlib import sha256

root=Path(sys.argv[1])
p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
def spans(node,y):
    crossings=[]
    for poly in node.get('d').split('Z'):
        pts=[tuple(map(float,p.split(','))) for p in poly.split() if ',' in p]
        for (x,v),(u,w) in zip(pts,pts[1:]+pts[:1]):
            if min(v,w)<=y<max(v,w):
                crossings.append(x+(u-x)*(y-v)/(w-v))
    xs=sorted(crossings)
    assert len(xs)%2==0
    return [(round(a,1),round(b,1)) for a,b in zip(xs[::2],xs[1::2]) if b-a>.01]

def warm(image):
    for y in (305,325,345):
        def skin(x):
            r,g,b=image.getpixel((x,y))
            return r>200 and g>150 and r>b+12 and r>g
        print(y,[(q[0],q[-1]) for k,a in groupby(range(560,825),skin)
                 if k and len(q:=list(a))>=5])
warm(Image.open('image.jpg').convert('RGB'))
for v in sys.argv[2:]:
    check=root/v/'check1'
    file=check/'draft-fullres.png'
    tree=ET.parse(root/v/p/'artwork.svg')
    parts={el.get('data-part'):el for el in tree.iter() if el.get('data-part')}
    for i in range(1,4):
        crop=f'region-{i}.png'
        if v in ("turnlash","tuckcurl") and i==3:
            assert "(704,192,64,64)" in (check/"report.txt").read_text()
            continue
        assert (check/crop).read_bytes()==(root/'forklight/check1'/crop).read_bytes()
    print(v,sha256(file.read_bytes()).hexdigest()[:12])
    image=Image.open(file).convert('RGB')
    if v=='forklight':
        original=image
    print('extent',ImageChops.difference(original,image).getbbox())
    warm(image)
    for row in (260,268,275,285):
        result=[]
        for part in ('lash-right','eye-right','hair-lock-right'):
            runs=spans(parts['A-'+part],row+.5)
            result.append([(a,b) for a,b in runs if b>740])
        print(row,*result)

ref=json.loads((root/'forklight.design').read_text())
for name in sys.argv[2:]:
    study=json.loads((root/(name+'.design')).read_text())
    changed={k for k in ref if ref[k]!=study[k]}
    expected=set()
    if name not in ('forklight','earcurl'):
        expected.update(('face','near-ear','neck'))
    if name in ('earcurl','earspace','turnlash','tuckcurl'):
        expected.add('hair-lock-right')
    if name in ('turnlash','veillash','tuckcurl'):
        expected.update(('eye-right','lash-right'))
    assert changed==expected,(name,changed)
