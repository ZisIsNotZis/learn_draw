"""Separate bow fill and a conservative round-stroke area bound in region 2."""
from pathlib import Path
from xml.etree import ElementTree as ET
from math import dist,pi
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-screens'))
from spans import slices
for node in ET.parse(sys.argv[1]).iter():
    key=node.get('id','')
    if key.startswith('fill-A-bow-ribbon'):
        for step in (1,.25):
            rows=slices(node,step)
            area=sum(max(0,min(b,672)-max(a,544))*step
                     for j in range(int(544/step),int(672/step)) for a,b in rows[j])
            print(key,step,round(area,2))
    elif key.startswith('A-bow-'):
        r=float(node.get('stroke-width'))/2
        points=[tuple(map(float,t.split(','))) for t in node.get('d').split() if ',' in t]
        assert node.get('d').count('M')==1
        # Include whole segments when their boxes reach the expanded square.
        length=groups=0
        previous=False
        for a,b in zip(points,points[1:]):
            hit=all(max(u,v)>=544-r and min(u,v)<=672+r for u,v in zip(a,b))
            if hit:
                groups+=int(not previous)
                length+=dist(a,b)
            previous=hit
        if length:
            # Each contiguous sweep needs just one starting disk.
            print(key,round(length,2),round(2*r*length+pi*r*r*groups,2))
