"""Check projected spot areas, changes of owner, colour and crop isolation."""
from pathlib import Path
import sys
from hashlib import sha256
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image

root=Path(sys.argv[1])
art=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/artwork.svg')
base=root/'forklight/check1'
def area(path):
    total=0.
    for ring in path.split('Z'):
        pts=[tuple(map(float,t.split(','))) for t in ring.split() if ',' in t]
        total+=sum(x*v-y*u for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]))/2
    return abs(total)

for key in ('forklight','lowlight','sidelight','lowrim','twolights'):
    d=root/key
    assert not (d/'image.jpg').exists()
    im=d/'check1/draft-fullres.png'
    rgb=np.asarray(Image.open(im).convert('RGB'),dtype=int)
    print(key,sha256(im.read_bytes()).hexdigest()[:12])
    for i in range(1,4):
        name=f'region-{i}.png'
        assert (base/name).read_bytes()==(d/'check1'/name).read_bytes()
    paths={n.get('id'):n.attrib for n in ET.parse(d/art).iter() if n.get('id')}
    if key=='forklight':
        original,control=paths,rgb
    changes={k for k in original.keys()|paths.keys() if paths.get(k)!=original.get(k)}
    assert all(k.startswith(('fill-A-iris-','fill-A-eye-','fill-A-glint-','fill-A-return-')) for k in changes)
    delta=np.abs(rgb-control).max(axis=2)
    if key!='forklight':
        ys,xs=np.nonzero(delta)
        assert min(ys)>=250 and max(ys)<300 and min(xs)>=610 and max(xs)<780
    for side in ('left','right'):
        def amounts(table):
            return {k:area(v['d']) for k,v in table.items()
                    if k.endswith('-'+side) and k.startswith(('fill-A-eye-','fill-A-iris-','fill-A-glint-','fill-A-return-'))}
        here,before=amounts(paths),amounts(original)
        shine=sum(n for k,n in here.items() if k.startswith(('fill-A-glint-','fill-A-return-')))
        print(side,round(shine,4),round(here['fill-A-eye-'+side]-before['fill-A-eye-'+side],4))
        assert abs(shine-before['fill-A-glint-'+side])<.005
        assert abs(sum(here.values())-sum(before.values()))<.01
