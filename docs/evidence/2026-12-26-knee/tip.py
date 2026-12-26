"""Measure short intervals of visible train before strokes beside the folded tip."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

p = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/artwork.svg')
for v in sys.argv[2:]:
    tree = ET.parse(Path(sys.argv[1])/v/p)
    train = next(el for el in tree.iter() if el.get('data-part')=='A-skirt-teal')
    for x in (75,100,125,150,175,200,225):
        cuts = []
        for poly in train.get('d').split('Z'):
            points = [tuple(map(float,pair.split(','))) for pair in poly.split() if ',' in pair]
            for (a,y),(b,z) in zip(points,points[1:]+points[:1]):
                if min(a,b)<=x<max(a,b):
                    cuts.append(y+(z-y)*(x-a)/(b-a))
        cuts.sort()
        assert len(cuts)%2==0
        print(v,x,[(round(y,2),round(z,2)) for y,z in zip(cuts[::2],cuts[1::2]) if z-y>.01])
