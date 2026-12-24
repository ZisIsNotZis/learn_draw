"""Verify controlled apron edits, the support behind region 3 and review plates."""
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image,ImageChops
import json,sys,hashlib

root=Path(sys.argv[1])
names='lashdepth freegrain hiprest hanggrain hangrest carryloop hitchloop bridgefold bridgehitch'.split()
a,b,c,d,e,f,g,h,i=[json.loads((root/(name+'.rails.json')).read_text()) for name in names]
def changes(old,new,key):
    x,y=old[key],new[key]
    assert x.keys()==y.keys()
    return {k for k in x if x[k]!=y[k]}
for study in (b,c,d,e,f,g,h,i):
    assert changes(a,study,'grids')=={'A-skirt-front','A-fold-mint','A-fold-shadow','A-underskirt'}
    assert changes(a,study,'marks')=={'A-skirt-hem-trim','A-skirt-pull-7','A-skirt-pull-24',
                                      'A-fold-mint-bank','A-fold-shadow-bank'}
for start,end in ((b,d),(c,e),(f,h),(g,i)):
    assert changes(start,end,'grids')=={'A-underskirt'}
    assert changes(start,end,'marks')==({'A-skirt-hem-trim'} if start in (b,c) else set())
    assert start['pairs']==end['pairs']

ref=Image.open('image.jpg').convert('RGB')
for name in names:
    folder=root/(name+'24')
    png=folder/'check1/draft-fullres.png'
    art=Image.open(png).convert('RGB')
    if name=='lashdepth':
        base=art
    print(name,hashlib.sha256(png.read_bytes()).hexdigest(),ImageChops.difference(base,art).getbbox())
    body=Image.open(folder/'body.png').convert('RGB')
    for orig,x in [(ref,0),(art,1028)]:
        assert body.crop((x,28,x+1024,692)).tobytes()==orig.crop((0,360,1024,1024)).tobytes()
    if (folder/"e.png").exists():
        detail=Image.open(folder/"e.png").convert("RGB")
        for orig,x in [(ref,0),(art,864)]:
            crop=orig.crop((470,685,900,985)).resize((860,600),Image.Resampling.NEAREST)
            assert detail.crop((x,28,x+860,628)).tobytes()==crop.tobytes()
    paths=ET.parse(next(folder.glob('.scratch/**/A-full-figure-v2/artwork.svg')))
    for path in paths.iter():
        if not path.get('data-class'):
            continue
        pts=[tuple(map(float,p.split(','))) for p in path.get('d').split() if ',' in p]
        here=[(x,y) for x,y in pts if 608<=x<736 and 896<=y<1024]
        if here:
            print(path.get('id'),*[tuple(round(t) for t in p) for p in (here[0],here[-1])])
