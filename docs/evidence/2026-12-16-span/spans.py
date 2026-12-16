"""Intersect projected visible surfaces with horizontal lines using SVG nonzero winding."""
from collections import defaultdict
import sys
import xml.etree.ElementTree as ET

paths = defaultdict(list)
for element in ET.parse(sys.argv[1]).iter():
    name = element.get('data-part')
    if name:
        for ring in element.get('d').split('Z'):
            points = [tuple(map(float,t.split(','))) for t in ring.split() if ',' in t]
            paths[name[2:]].extend(zip(points,points[1:]+points[:1]))


def intervals(edges,y):
    events = []
    for (x,a),(u,b) in edges:
        if min(a,b)<=y<max(a,b):
            events.append((x+(u-x)*(y-a)/(b-a),1 if b>a else -1))
    winding = 0
    for x,delta in sorted(events):
        if not winding:
            start = x
        winding += delta
        if not winding and x-start>.05:
            yield start,x
    assert not winding


for name,edges in paths.items():
    if name.startswith(('face','eye-','waist','bodice','left-sleeve','right-sleeve','skirt','fold-cream','arm','hand','bow-')):
        xs,ys = zip(*(a for a,b in edges))
        print(name,*(round(v) for v in (min(xs),min(ys),max(xs),max(ys))))
for y in (290,350,460,500,550,600,650,690,720,740,760,780,800,850,900):
    spans = sorted((a,b,k) for k,edges in paths.items() for a,b in intervals(edges,y) if b-a>=1)
    print(y,' '.join(f'{k}:{a:.0f}-{b:.0f}' for a,b,k in spans))

# The last cloth-to-cloth contact above the cuff locates the armpit.
def gap(y):
    shirt = list(intervals(paths['bodice-upper'],y))
    puff = list(intervals(paths['right-sleeve'],y))
    if shirt and puff:
        return puff[0][0]-shirt[-1][1]


contacts = [y/4 for y in range(4*1024) if gap(y/4) is not None and abs(gap(y/4))<.05]
print('last contact', max(contacts))
for y in (550,575,600):
    print('gap',y,round(gap(y),1))
for y in (770,780,800,820,850,880,900):
    runs = list(intervals(paths['fold-cream'],y))
    print('far return',y,[(round(a,1),round(b,1)) for a,b in runs])
