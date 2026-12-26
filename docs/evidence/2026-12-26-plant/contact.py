"""Locate the change after projection and measure how much hand the light crosses."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from PIL import Image, ImageChops
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

root = Path(sys.argv[1])
art = '.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/artwork.svg'
def inspect(kind):
    paths=list(ET.parse(root/kind/art).iter())
    lights={}
    for node in paths:
        if 'mix-blend-mode:screen' in node.get('style',''):
            for y,spans in sections(node.attrib['d']).items():
                lights.setdefault(y,[]).extend(spans)
    found=set()
    for node in paths:
        name=node.get('data-part','')
        if not name.startswith(('A-far-digit','A-far-palm','A-far-thumb')):
            continue
        found.add(name)
        rows=sections(node.attrib['d'])
        area=lit=0
        xs=[]
        for y,runs in rows.items():
            for a,b in union(runs):
                xs.extend((a,b))
                area+=b-a
                lit+=sum(max(0,min(b,d)-max(a,c)) for c,d in union(lights.get(y,[])))
        print(kind,name,round(min(xs)),round(max(xs)),min(rows),max(rows),
              round(area,1),round(lit,1))
    assert len(found)==6
    return Image.open(root/kind/'check1/draft-fullres.png').convert('RGB')

print('changed bounds',ImageChops.difference(inspect('plant'),inspect('loose')).getbbox())
for kind in ('loose','plant'):
    tree=ET.parse(root/kind/art)
    for side,keys in [('far',('A-far-palm','A-far-digit','A-far-thumb')),
                      ('near',('A-hand','A-finger','A-thumb'))]:
        vertices=[tuple(map(float,p.split(','))) for node in tree.iter()
                  if node.get('data-part','').startswith(keys)
                  for p in node.attrib['d'].split() if ',' in p]
        x,y=zip(*vertices)
        print(kind,side,'bounds',*(round(v,1) for v in (min(x),max(x),min(y),max(y))))
