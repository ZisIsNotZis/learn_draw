"""Intersect the binding with both visible sides of its support in SVG units."""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-24-edging'))
from coverage import points,cloth,pen,union

paths={e.get('id'):e for e in ET.parse(sys.argv[1]).iter() if e.tag.endswith('path')}
def rings(e):
    return [points(s) for s in e.get('d').split('Z') if s.strip()]
front,blue=sorted((p for p in paths.values() if p.get('data-part')=='A-underskirt'),
                  key=lambda p:p.get('fill')=='#a8c4d4')
assert blue.get('fill')=='#a8c4d4'
a,b=rings(front),rings(blue)
line=points(paths['A-skirt-hem-trim-0'].get('d'))
for k,p in paths.items():
    if p.get('stroke-width'):
        hits=[(round(x),round(y)) for x,y in points(p.get('d')) if 608<=x<736 and 896<=y<1024]
        if hits:
            print(k,hits[0],hits[-1])
def section(x,r):
    ink=list(pen(line,r,x))
    def covered(rings):
        return [(max(m,u),min(n,v)) for m,n in cloth(rings,x)
                for u,v in ink if m<v and n>u]
    white,lining=covered(a),covered(b)
    face,reverse=union(white),union(lining)
    outside=union(ink)-union(white+lining)
    assert face+reverse-union(white+lining)<.01,(x,face,reverse,outside)
    return face,reverse,outside,union(cloth(b,x))-reverse
for radius in (1.75,9.5):
    for x in (400,480,540,608,648,680,710):
        print(radius,x,*(round(z,2) for z in section(x,radius)))
    for samples in (1,4):
        areas=[sum(col)/samples for col in zip(*(section((i+.5)/samples,radius)
               for i in range(1024*samples)))]
        print(radius,samples,*(round(z,2) for z in areas))
