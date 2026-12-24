"""Verify the enlarged lap against both originals and identify affected surfaces."""
from pathlib import Path
from PIL import Image,ImageChops
import sys,json
import xml.etree.ElementTree as ET
from hashlib import sha256
root,plates=map(Path,sys.argv[1:])
p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
ref=Image.open('image.jpg').convert('RGB')
frames=[]
paths=[]
for v,n in [('azurewide',1040),('recede',1044)]:
    x=root/v
    file=x/'check1/draft-fullres.png'
    frame=Image.open(file).convert('RGB')
    frames.append(frame)
    pair=Image.open(plates/f'p{n}/08.png').convert('RGB')
    assert pair.size==(2084,868)
    for left,src in [(0,ref),(1044,frame)]:
        assert pair.crop((left,28,left+1040,868)).tobytes()==src.crop(
             (470,580,990,1000)).resize((1040,840),Image.Resampling.NEAREST).tobytes()
    report=json.loads((x/p/'build-report.json').read_text())
    assert not report['missing_objects'] and not report['undeclared_parts']
    print(v,report['faces'],sha256(file.read_bytes()).hexdigest())
    paths.append({node.get('id'):node.attrib for node in ET.parse(x/p/'artwork.svg').iter()
                  if node.tag.endswith(('path','rect'))})
a,b=paths
print('changed',sorted(k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)))
print('bounds',ImageChops.difference(*frames).getbbox())
