"""Check the crop and bound visible differences to the waist and blouse."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
from PIL import Image

files = list(map(Path,sys.argv[1:]))
assert len(files)==3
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


old,*others=map(paths,files)
for other in others:
    assert old.keys()==other.keys()
    changed={key for key in old if old[key]!=other[key]}
    assert 'A-blouse-placket-0' in changed
    assert all(key.startswith(('A-blouse-','fill-A-blouse-fall-',
               'A-waist-band-contact-','fill-A-bodice-upper','fill-A-waist-band'))
               for key in changed)
    print(len(changed),'of',len(old),'paths differ')
