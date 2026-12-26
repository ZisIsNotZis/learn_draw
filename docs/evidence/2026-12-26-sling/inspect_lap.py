"""Check projected clip ownership and locate arm, folds and loop before light."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

def inspect(file):
    tree=ET.parse(file)
    clip='A-skirt-hem-trim-support'
    layers=set()
    covered=set()
    for n in tree.iter():
        name=n.get('data-part')
        key=n.get('id','')
        if name=='A-underskirt':
            layers.add('#'+key)
        if key==clip:
            covered={u.get('href') for u in n}
        if key==clip+'-ink':
            assert n.get('clip-path')==f'url(#{clip})'
            assert all(p.get('stroke')=='none' and p.get('d').endswith('Z') for p in n)
        if name in ('A-skirt-front','A-far-arm','A-underskirt') or key.startswith('A-skirt-pull-'):
            pts=[tuple(map(float,p.split(','))) for p in n.get('d').split() if ',' in p]
            x,y=zip(*pts)
            spans=sections(n.get('d'))
            area=sum(b-a for runs in spans.values() for a,b in union(runs))
            print(name or key,n.get('fill'),*[round(q,1) for q in (min(x),max(x),min(y),max(y),area)])
    print('clip layers',len(covered))
    return covered and layers==covered

assert not inspect(sys.argv[1])
assert inspect(sys.argv[2])
