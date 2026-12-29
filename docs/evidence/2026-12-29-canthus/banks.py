"""Vertical crossings of visible compound fills. Respect nonzero winding."""
from xml.etree import ElementTree as ET
import sys
for file in sys.argv[1:]:
    print(file)
    paths={}
    for node in ET.parse(file).iter():
        if not node.get('id','').startswith('fill-'): continue
        name=node.get('data-part')[2:]
        for sub in node.get('d').split('Z'):
            ring=[tuple(map(float,p.split(','))) for p in sub.split() if ',' in p]
            for (x,y),(u,v) in zip(ring,ring[1:]+ring[:1]):
                if max(x,u)>=618 and min(x,u)<=781:
                    paths.setdefault(name,[]).append((x,y,u,v))
    for col in (618,624,630,642,650,705,720,735,750,760,770,775,780):
        c=col+.5
        intervals=[]
        for name,edges in paths.items():
            hits=sorted((y+(c-x)*(v-y)/(u-x),1 if u>x else -1) for x,y,u,v in edges if min(x,u)<=c<max(x,u))
            level=0
            for a,sign in hits:
                if level==0: start=a
                level+=sign
                if not level and a-start>.4 and a>240 and start<300:
                    intervals.append((round(start),round(a),name))
        print(col,*sorted(intervals))
