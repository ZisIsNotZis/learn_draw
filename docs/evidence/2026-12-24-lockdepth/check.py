"""Check shoulder plates and identify which filled parts and ink paths change."""
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image,ImageChops
import sys
def paths(root):
    file,=root.glob(".scratch/*/evidence/*/artwork.svg")
    return {e.get("id"):e.attrib for e in ET.parse(file).iter() if e.get("d")}
def draft(root):
    return Image.open(root/"check1/draft-fullres.png").convert("RGB")
base,negative,arc=map(Path,sys.argv[1:])
for a,b in ((base,arc),(negative,arc)):
    x,y=paths(a),paths(b)
    changed={k for k in x.keys()|y.keys() if x.get(k)!=y.get(k)}
    print(a,b,sorted(changed))
    allowed=('A-hair-underlock-',)
    if a==base:
        allowed+=('A-arm-side-', 'A-right-cuff-', 'A-right-sleeve-', 'A-blouse-yoke-',
                  'A-hair-fall-right-', 'fill-A-hair-underlock', 'fill-A-arm-tone-',
                  'fill-A-bodice-upper', 'fill-A-hair-fall-right-shade',
                  'fill-A-right-cuff','fill-A-right-sleeve')
    assert changed and all(k.startswith(allowed) for k in changed)
    print(ImageChops.difference(draft(a),draft(b)).getbbox())
for root in (base,arc):
    pair=Image.open(root/'arm.png').convert('RGB')
    assert pair.size==(732,738)
    for offset,source in ((0,Image.open('image.jpg').convert('RGB')),(368,draft(root))):
        assert pair.crop((offset,28,offset+364,738)).tobytes()==source.crop((660,268,1024,978)).tobytes()
