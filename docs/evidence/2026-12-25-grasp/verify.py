"""Check the two ablations in the compiled scene and the local comparison panels."""
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops

root,plates = map(Path,sys.argv[1:])
teacher = Image.open('image.jpg').convert('RGB')
images,svg,paths = {},{},{}
for v,i in [('seaglass',1137),('pair',1142),('noarc',1143),('pairplain',1144),
            ('drawcloth',1147),('broadturn',1148)]:
    d = root/v/'.scratch/35-r1-articulated-study/evidence/A-full-figure-v2'
    report = json.loads((d/'build-report.json').read_text())
    assert not report['missing_objects'] and not report['undeclared_parts']
    svg[v] = (d/'artwork.svg').read_bytes()
    paths[v] = {n.get('id'):n.attrib for n in ET.fromstring(svg[v]).iter() if n.get('id')}
    images[v] = Image.open(root/v/'check1/draft-fullres.png').convert('RGB')
    pair = Image.open(plates/f'p{i}/06.png').convert('RGB')
    assert pair.size==(1300,656),pair.size
    for x,src in [(0,teacher),(652,images[v])]:
        block=src.crop((700,710,1024,1024)).resize((648,628),Image.Resampling.NEAREST)
        assert block.tobytes()==pair.crop((x,28,x+648,656)).tobytes()
for with_arc,without in [('seaglass','noarc'),('pair','pairplain')]:
    bare,count = re.subn(rb'<!-- A-rose-return: .*?<path id="A-rose-return" [^>]+/>\n',b'',svg[with_arc],flags=re.S)
    assert count==1 and bare==svg[without]
for a,b in [('seaglass','pair'),('noarc','pairplain'),('seaglass','noarc'),('pair','pairplain')]:
    changed = sorted(k for k in paths[a].keys()|paths[b].keys() if paths[a].get(k)!=paths[b].get(k))
    print(a,b,ImageChops.difference(images[a],images[b]).getbbox(),changed)
    if b.startswith('pair') and a!='pair':
        for key in ('fill-A-arm-tone-d9dfcd','fill-A-hand','fill-A-thumb','fill-A-finger-1','fill-A-finger-2'):
            assert paths[a][key]==paths[b][key]

for key in ('drawcloth','broadturn'):
    a,b = paths['seaglass'],paths[key]
    changed = sorted(k for k in a.keys()|b.keys() if a.get(k)!=b.get(k))
    print(key, ImageChops.difference(images['seaglass'],images[key]).getbbox(),changed)
    assert a['fill-A-hand']==b['fill-A-hand']
    assert a['fill-A-thumb']==b['fill-A-thumb']
    assert a['A-rose-return']==b['A-rose-return']
