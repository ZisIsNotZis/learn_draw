"""Check fixed supports and locate moving parts on each depth-clipped plate."""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from collections import defaultdict

def check(file):
    fixed={}
    visible=defaultdict(list)
    for node in ET.parse(file).iter():
        name=node.get('data-part','')
        if name.startswith(('A-hand','A-finger-','A-thumb','A-skirt-','A-underskirt','A-fold-')):
            fixed[node.get('id')]=node.attrib
        if name in ('A-arm','A-hand','A-far-arm','A-face','A-blouse-fall-near','A-blouse-fall-far'):
            visible[name].extend(tuple(map(float,p.split(','))) for p in node.get('d').split() if ',' in p)
    print(Path(file).parts[-6],len(fixed))
    for name,pts in sorted(visible.items()):
        x,y=zip(*pts)
        print(name,*[round(v,1) for v in (min(x),max(x),min(y),max(y))])
    return fixed

base,rear,front=map(check,sys.argv[1:])
for plate in rear,front:
    delta=[key for key in set(base)|set(plate) if base.get(key)!=plate.get(key)]
    print('changed visible paths',delta)
    assert base and not any(key.startswith(('fill-A-hand','fill-A-finger','fill-A-thumb')) for key in delta)
# Measure any changed train silhouette independently of polygon splits.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union
def spans(plate):
    return {y:union(runs) for y,runs in sections(plate['fill-A-skirt-teal']['d']).items()}
a=spans(base)
for plate in rear,front:
    b=spans(plate)
    changed=[]
    for y in sorted(a.keys()|b.keys()):
        u,v=a.get(y,[]),b.get(y,[])
        if len(u)!=len(v) or any(abs(x-z)>.01 for s,t in zip(u,v) for x,z in zip(s,t)):
            changed.append(y)
    print('train sections changed',len(changed),changed[:3],changed[-3:])
for file in sys.argv[1:]:
    groups=defaultdict(lambda:defaultdict(list))
    for n in ET.parse(file).iter():
        name=n.get('data-part')
        if name in ('A-arm','A-skirt-teal','A-underskirt','A-skirt-front'):
            for y,runs in sections(n.get('d')).items():
                groups['arm' if name=='A-arm' else 'cloth'][y].extend(runs)
    for y in range(770,835,5):
        left=min(x for x,_ in groups['arm'][y])
        edge=max(x for _,x in groups['cloth'][y] if x<=left+.01)
        print(y,round(left,1),round(edge,1),round(left-edge,1))
