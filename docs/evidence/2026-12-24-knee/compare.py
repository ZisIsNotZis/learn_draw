"""Separate changed geometry from ink, and check that knee motion carries the crest."""
import json,sys
from pathlib import Path
from PIL import Image

base,pin,pull,seat,loft,held=all_runs=[json.loads((Path(d)/'support.json').read_text()) for d in sys.argv[1:]]
def changes(a,b,key):
    x,y=a[key],b[key]
    return {n for n in x.keys()|y.keys() if x.get(n)!=y.get(n)}

for a,b in ((base,pull),(pin,seat)):
    assert a['grids']==b['grids'] and a['pairs']==b['pairs']
    assert changes(a,b,'marks')=={'A-skirt-pull-10','A-skirt-pull-7'}
for a,b in ((base,pin),(pull,seat),(loft,held)):
    assert changes(a,b,'grids')=={'A-skirt-front','A-underskirt'}
    assert changes(a,b,'marks')=={'A-skirt-hem-trim','A-skirt-pull-7' if a is not base else 'A-skirt-pull-10'}
    assert a['pairs'][1][0]==b['pairs'][1][0]
assert [e for e,_ in loft['pairs']]==[e for e,_ in held['pairs']]
def travel(run):
    return run['pairs'][-1][1][0]-run['pairs'][0][1][0]
print('crest displacement',*[round(travel(r),2) for r in all_runs])
assert travel(base)<0<travel(pin)<travel(held)
assert all(a[1][0]<b[1][0] for a,b in zip(held['pairs'],held['pairs'][1:]))
ref=Image.open('image.jpg').convert('RGB')
for root in map(Path,sys.argv[1:]):
    plate=Image.open(root/'body.png').convert('RGB')
    assert plate.size==(2052,692)
    for source,x in ((ref,0),(Image.open(root/'check1/draft-fullres.png').convert('RGB'),1028)):
        assert plate.crop((x,28,x+1024,692)).tobytes()==source.crop((0,360,1024,1024)).tobytes()
