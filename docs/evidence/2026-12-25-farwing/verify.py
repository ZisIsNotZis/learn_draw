"""Track changes through the waist and ensure the paired native crops are exact."""
from pathlib import Path
import json
import sys
import xml.etree.ElementTree as ET
from PIL import Image,ImageChops

root,plates = map(Path,sys.argv[1:])
teacher = Image.open('image.jpg').convert('RGB')
frames,paths = {},{}
for v,i in [('seaglass',1137),('waistwing',1152),('openfall',1153),('openwing',1154)]:
    d = root/v/'.scratch/35-r1-articulated-study/evidence/A-full-figure-v2'
    report = json.loads((d/'build-report.json').read_text())
    assert not report['undeclared_parts'] and not report['missing_objects']
    paths[v] = {n.get('id'):n.attrib for n in ET.parse(d/'artwork.svg').iter() if n.get('id')}
    frames[v] = Image.open(root/v/'check1/draft-fullres.png').convert('RGB')
    pair = Image.open(plates/f'p{i}/06.png').convert('RGB')
    assert pair.size == (1384,878)
    for x,src in [(0,teacher),(694,frames[v])]:
        crop = src.crop((435,384,780,809)).resize((690,850),Image.Resampling.NEAREST)
        assert crop.tobytes()==pair.crop((x,28,x+690,878)).tobytes()
for a,b in [('seaglass','waistwing'),('openfall','openwing'),('seaglass','openfall'),('waistwing','openwing')]:
    changed = sorted(k for k in paths[a].keys()|paths[b].keys() if paths[a].get(k)!=paths[b].get(k))
    print(a,b,ImageChops.difference(frames[a],frames[b]).getbbox(),changed)
    if b.endswith('wing') and not a.endswith('wing'):
        assert all(k.startswith(('fill-A-waist-wing','A-wing-edge')) for k in changed)
