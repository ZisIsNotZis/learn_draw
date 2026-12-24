"""Separate the visible strokes from the material grid and compare interventions."""
import math
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from PIL import Image,ImageChops

root=Path(sys.argv[1])
p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
def paths(v):
    return {n.get('id'):n.attrib for n in ET.parse(root/v/p/'artwork.svg').iter()
            if n.tag.endswith(('path','rect'))}
def points(node):
    return [tuple(map(float,q.split(','))) for q in node['d'].split() if ',' in q]

names=['crest','spill','bias','confluence']
base,hem,fold,both=map(paths,names)
def differences(a,b):
    return {k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}
print('hem',sorted(differences(base,hem)))
print('gather',sorted(differences(base,fold)))
assert differences(base,hem)==differences(fold,both)
assert differences(base,fold)==differences(hem,both)
for v,d in zip(names,[base,hem,fold,both]):
    rim=points(d['A-blouse-fall-near-rim-0'])
    bank=points(d['A-fold-mint-bank-0'])
    print(v,'low',max(rim,key=lambda p:p[1]),'bank',bank[0],bank[-1],
          'length',round(sum(map(math.dist,bank,bank[1:])),1))
    for i in range(1,4):
        rel=f'check1/region-{i}.png'
        assert (root/v/rel).read_bytes()==(root/'crest'/rel).read_bytes()
def frame(v):
    return Image.open(root/v/'check1/draft-fullres.png').convert('RGB')
a,b,c,d=map(frame,names)
assert not ImageChops.difference(ImageChops.difference(a,b),ImageChops.difference(c,d)).getbbox()
assert not ImageChops.difference(ImageChops.difference(a,c),ImageChops.difference(b,d)).getbbox()

# Repartitioning the apron also changed the serialized train path. Test its
# visible spans independently and account for the low outlier in the native diff.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-screens'))
from spans import slices
wedge=paths('wedge')
assert differences(base,wedge)==differences(base,fold)|{'fill-A-skirt-teal'}
for step in (1,.25):
    assert slices(base['fill-A-skirt-teal'],step)==slices(wedge['fill-A-skirt-teal'],step)
delta=ImageChops.difference(a,frame('wedge'))
print('below gather',delta.crop((0,780,1024,1024)).getextrema())
