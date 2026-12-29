"""Section compiled fills and stroke centrelines just inside the lower frame."""
from xml.etree import ElementTree as ET
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import union

for y in (1023.5,1010.5,995.5,970.5,950.5,925.5,900.5):
    rows=[]
    for node in ET.parse(sys.argv[1]).iter():
        if not node.get('d'): continue
        name=node.get('id','')
        if name.startswith('A-field-'): continue
        stroke=node.get('fill')=='none'
        spans=[]
        for sub in node.get('d').split('Z'):
            ring=[tuple(map(float,p.split(','))) for p in sub.split() if ',' in p]
            if not ring: continue
            hits=sorted(x+(y-b)*(u-x)/(v-b) for (x,b),(u,v) in zip(ring,ring[1:]+([] if stroke else ring[:1])) if min(b,v)<=y<max(b,v))
            if stroke: spans.extend((x,x) for x in hits)
            else:
                assert len(hits)%2==0
                spans.extend(zip(hits[::2],hits[1::2]))
        for a,b in union(spans):
            if b>=0 and a<=1024: rows.append((round(a,1),round(b,1),name))
    print(y,*sorted(rows),sep='\n')
