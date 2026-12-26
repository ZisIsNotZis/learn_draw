"""Compare visible hand geometry and cloth footprint before pen and light."""
import sys
from xml.etree import ElementTree as ET
from collections import defaultdict

def surfaces(file):
    found = defaultdict(list)
    for p in ET.parse(file).iter():
        name = p.get('data-part','')
        if name.startswith(('A-finger-', 'A-hand', 'A-thumb', 'A-arm', 'A-far-arm',
                            'A-blouse-fall-', 'A-skirt-teal', 'A-skirt-front')):
            found[name].append((p.get('fill'),p.attrib['d']))
    return found

before,after = map(surfaces,sys.argv[1:])
assert before.keys()==after.keys() and len(before)>=12
for name in sorted(after):
    new,old = after[name],before[name]
    if not name.startswith('A-blouse-fall-'):
        assert sorted(d for _,d in new)==sorted(d for _,d in old),name
        if not name.startswith('A-skirt-'):
            assert (old!=new)==(name in ('A-finger-3','A-finger-4')),name
    for paths in (old,new):
        area,vertices = 0,[]
        for _,d in paths:
            for ring in d.split('Z'):
                pts = [tuple(map(float,p.split(','))) for p in ring.split() if ',' in p]
                vertices.extend(pts)
                area += abs(sum(x*v-y*u for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1])))/2
        xs,ys = zip(*vertices)
        print(name,*(round(v,1) for v in (min(xs),max(xs),min(ys),max(ys),area)))
