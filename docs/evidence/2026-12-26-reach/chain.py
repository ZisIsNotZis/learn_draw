"""Section the far sleeve and arm after depth clipping, before light and ink."""
import sys
from xml.etree import ElementTree as ET


def spans(path,y):
    hits=[]
    for sub in path.split('Z'):
        ring=[tuple(map(float,p.split(','))) for p in sub.split() if ',' in p]
        for (u,v),(x,h) in zip(ring,ring[1:]+ring[:1]):
            if min(v,h)<=y<max(v,h):
                hits.append(u+(x-u)*(y-v)/(h-v))
    hits.sort()
    assert len(hits)%2==0
    return list(zip(hits[::2],hits[1::2]))


for file in sys.argv[1:]:
    print(file)
    paths=[(n.get('data-part'),n.get('d')) for n in ET.parse(file).iter()
           if n.get('data-part') in ('A-left-sleeve','A-left-cuff','A-far-arm')]
    for y in range(460,781,10):
        at=[(name,round(a),round(b)) for name,path in paths for a,b in spans(path,y+.5) if b-a>=1]
        print(y,at)
