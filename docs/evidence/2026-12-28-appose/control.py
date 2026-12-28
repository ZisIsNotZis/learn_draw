"""Repaint identical depth-clipped banks separately. Check signed outlines first."""
from pathlib import Path
from xml.etree import ElementTree as ET
from decimal import Decimal
import re
import sys

def area(d):
    total=Decimal(0)
    for ring in d.split('Z'):
        pts=[tuple(map(Decimal,p.split(','))) for p in ring.split() if ',' in p]
        if not pts: continue
        total+=sum(x*v-y*u for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]))/2
    return total

src,out=map(Path,sys.argv[1:])
svg=src.read_text()
nodes={el.get('id'):el for el in ET.fromstring(svg).iter() if el.get('id')}
names=['A-hand','A-thumb',*(f'A-finger-{i}' for i in range(1,5))]
parts=[nodes['fill-'+key] for key in names]
joint=nodes['skin-hand-0']
assert all(n.get('fill')==joint.get('fill') and n.get('fill-rule')=='nonzero' for n in parts)
before=sum(area(n.get('d')) for n in parts)
after=area(joint.get('d'))
print('signed area',before,after)
assert before==after and before<0
# Keep the draw order of the single coat. Only split its fill operations.
separate=[]
for name in names:
    pat=r'<defs>\s*(<path id="fill-'+name+r'" [^>]+/>)\s*</defs>'
    separate.append(re.search(pat,svg).group(1))
    svg=re.sub(pat,'',svg)
svg,count=re.subn(r'<path id="skin-hand-0" [^>]+/>','\n'.join(separate),svg)
assert count==1
ET.fromstring(svg)
out.write_text(svg)
