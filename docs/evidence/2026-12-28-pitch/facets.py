"""No soft ramps. Check emitted light order and cloth strokes crossing the light."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

root=ET.parse(sys.argv[1])
light=[]
pen=[]
for i,node in enumerate(root.iter()):
    if node.tag.endswith('linearGradient'):
        stops=[(float(s.get('offset')),s.get('stop-color')) for s in node]
        assert stops[0][0]==0 and stops[-1][0]==1
        assert all(x==y or (x<y and a==b) for (x,a),(y,b) in zip(stops,stops[1:]))
    if node.get('style')=='mix-blend-mode:screen':
        light.append((i,sections(node.get('d'))))
    if node.get('data-class'):
        pen.append((i,node))
assert len(light)==5 and light[-1][0]<pen[0][0]
covered=set()
for _,node in pen:
    name=node.get('id')
    if not name.startswith(('A-skirt-','A-fold-')):continue
    for token in node.get('d').split():
        if ',' not in token:continue
        x,y=map(float,token.split(','))
        if 0<x<1024 and 0<y<1024 and any(a<x<b for _,s in light for a,b in union(s.get(int(y),[]))):
            covered.add(name)
            break
print('Skirt strokes with vertices inside reflections',sorted(covered))
assert covered
