"""Keep the character fixed while testing collar placement and hair spread."""
import sys,json,hashlib
from pathlib import Path
from PIL import Image,ImageChops
root=Path(sys.argv[1])
names='turnseat droppedcollar windbank dressed'.split()
runs=[json.loads((root/(name+'.pins')).read_text()) for name in names]
a,b,c,d=[run['parts'] for run in runs]
for left,right in ((a,c),(b,d)):
    assert left.keys()==right.keys()
    assert {k for k in left if left[k]!=right[k]}=={'A-hair-underlock'}
for k in a:
    if k.startswith(('A-hat','A-eye','A-pupil','A-iris','A-finger','A-skirt')) or k in {
            'A-waist-band','A-hand','A-face','A-mouth','A-underskirt'}:
        assert a[k]==b[k]==c[k]==d[k],k
assert len({tuple(r['wrist']) for r in runs})==1
ref=Image.open("image.jpg").convert('RGB')
for v in names:
    folder=root/(v+'24')
    png=folder/'check1/draft-fullres.png'
    art=Image.open(png).convert('RGB')
    if v=='turnseat':
        base=art
    print(v,hashlib.sha256(png.read_bytes()).hexdigest(),ImageChops.difference(base,art).getbbox())
    pair=Image.open(folder/'g.png').convert('RGB')
    for orig,x in [(ref,0),(art,603)]:
        assert pair.crop((x,28,x+599,563)).tobytes()==orig.crop((425,180,1024,715)).tobytes()
