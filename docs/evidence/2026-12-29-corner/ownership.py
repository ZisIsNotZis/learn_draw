"""Read only the visible SVG regions, including islands in a compound path."""
import sys
from xml.etree import ElementTree as ET
for path in sys.argv[1:]:
    print(path)
    paths=[(e.get('data-part'),e.get('d')) for e in ET.parse(path).iter()
           if e.get('data-part','').startswith(('A-hair-brow','A-lash-right','A-eye-right','A-iris-right'))]
    for x in range(705,781,5):
        spans=[]
        for name,d in paths:
            events=[]
            for sub in d.split('Z'):
                pts=[tuple(map(float,v.split(','))) for v in sub.split() if ',' in v]
                for (u,v),(a,b) in zip(pts,pts[1:]+pts[:1]):
                    if min(u,a)<=x<max(u,a):
                        events.append((v+(x-u)*(b-v)/(a-u),1 if a>u else -1))
            winding=0
            for y,delta in sorted(events):
                if not winding: start=y
                winding+=delta
                if not winding and 225<y<315:
                    spans.append((start,name,round(y,1)))
            assert not winding
        print(x,' '.join(f'{name[2:]} {start:.1f}-{y}' for start,name,y in sorted(spans)))
