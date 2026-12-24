"""Separate the two interior strokes from fill, silhouette and seam geometry."""
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image,ImageChops
import sys
root=Path(sys.argv[1])
p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
def paths(v):
    return {n.get('id'):n.attrib for n in ET.parse(root/v/p/'artwork.svg').iter()
            if n.tag.endswith(('path','rect'))}
def frame(v):
    return Image.open(root/v/'check1/draft-fullres.png').convert('RGB')
def diff(a,b):
    return {k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}
base=paths('droop')
for v in ('fork','flaretip','whisper'):
    for i in range(1,4):
        rel=f'check1/region-{i}.png'
        assert (root/v/rel).read_bytes()==(root/'droop'/rel).read_bytes()
    print(v,sorted(diff(base,paths(v))))
a,b=paths('fork'),paths('whisper')
print('ink',sorted(diff(a,b)),ImageChops.difference(frame('fork'),frame('whisper')).getbbox())
assert diff(a,b)=={'A-hair-underlock-inner-0','A-hair-underlock-tip-outer-0'}
