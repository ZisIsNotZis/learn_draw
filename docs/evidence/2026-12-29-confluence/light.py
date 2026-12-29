"""Check the actual transmitted light paths against arm fills and skirt ink."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

root=ET.parse(sys.argv[1])
rays={}
arms={}
strokes=[]
for i,node in enumerate(root.iter()):
    key=node.get('id','')
    if key.endswith('-spectrum'):
        stops=[(float(s.get('offset')),s.get('stop-color')) for s in node]
        assert stops[0][0]==0 and stops[-1][0]==1
        assert all(x==y or (x<y and a==b) for (x,a),(y,b) in zip(stops,stops[1:]))
    if node.get('style')=='mix-blend-mode:screen':
        rays[i]=sections(node.get('d'))
    if node.get('data-part') in ('A-arm','A-far-arm') and key.startswith('fill-'):
        arms[key]=sections(node.get('d'))
    if node.get('data-class') and key.startswith(('A-skirt-','A-fold-')):
        strokes.append((i,node))
assert len(rays)==5 and len(arms)>=2 and max(rays)<min(i for i,_ in strokes)
for key,rows in arms.items():
    for y,spans in rows.items():
        for ray in rays.values():
            assert not any(max(a,c)<min(b,d) for a,b in spans for c,d in ray.get(y,[])),(key,y)
covered=set()
for _,node in strokes:
    for token in node.get('d').split():
        if ',' not in token:continue
        x,y=map(float,token.split(','))
        if 0<x<1024 and 0<y<1024 and any(a<x<b for s in rays.values() for a,b in union(s.get(int(y),[]))):
            covered.add(node.get('id'))
            break
assert covered
print(len(covered),'skirt strokes with vertices inside reflections')
