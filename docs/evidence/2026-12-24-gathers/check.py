"""Confirm line isolation and verify that the paired crops retain their full context."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
from PIL import Image

files = list(map(Path,sys.argv[1:]))
assert len(files)==4
reference = Image.open('image.jpg').convert('RGB')
for file in files:
    root = file.parents[4]
    image = Image.open(root/'check1/draft-fullres.png').convert('RGB')
    pair = Image.open(root/'body.png').convert('RGB')
    assert pair.size==(2052,692)
    for source,left in ((reference,0),(image,1028)):
        assert pair.crop((left,28,left+1024,692)).tobytes()==source.crop((0,360,1024,1024)).tobytes()


def paths(file):
    result={}
    for path in ET.parse(file).iter('{http://www.w3.org/2000/svg}path'):
        key=path.get('id')
        assert key not in result
        result[key]=path.attrib
    return result


old,inset,banks,wrapped = map(paths,files)
assert all(banks[k]==v for k,v in inset.items())
assert banks.keys()-inset.keys()=={'A-fold-mint-bank-0','A-fold-shadow-bank-0'}
print('unchanged paths',len(inset))
for name,version in [('inset',inset),('banks',banks),('wrapbelt',wrapped)]:
    modified=[k for k in old if version.get(k)!=old[k]]
    print(name,'modified',len(modified),'added',len(version.keys()-old.keys()))
    for key in old:
        if key.startswith(('A-hand-','A-arm-','A-finger-','A-thumb-','A-right-cuff','A-left-cuff')):
            assert old[key]==version[key],key
