"""Separate a change to the crease from changing the cloth that carries the dye."""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image,ImageChops

root=Path(sys.argv[1])
p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
def paths(v):
    return {n.get('id'):n.attrib for n in ET.parse(root/v/p/'artwork.svg').iter()
            if n.tag.endswith(('path','rect'))}
def image(v):
    return Image.open(root/v/'check1/draft-fullres.png').convert('RGB')

base=paths('pairedge')
for v in ('rewind','fall','stitch'):
    d=paths(v)
    change={k for k in d.keys()|base.keys() if d.get(k)!=base.get(k)}
    print(v,sorted(change))
    delta=ImageChops.difference(image('pairedge'),image(v))
    print('x450',delta.crop((450,765,451,850)).getextrema())
    print('first opening',delta.crop((440,765,461,850)).getextrema())
    print('hip',delta.crop((735,720,820,910)).getextrema())
    if v=='fall': fall=d
    if v=='stitch':
        assert {k:a for k,a in d.items() if a.get('data-class')}=={
            k:a for k,a in fall.items() if a.get('data-class')}
