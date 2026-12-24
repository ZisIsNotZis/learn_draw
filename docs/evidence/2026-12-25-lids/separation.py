"""Sample actual clipped crease paths against visible brow and lash polygons."""
from math import ceil,dist
import sys
from xml.etree import ElementTree as ET
import cv2
import numpy as np

def coords(path):
    return [tuple(map(float,v.split(','))) for v in path.split() if ',' in v]

def rings(node):
    return [np.array(coords(s),dtype=np.float32) for s in node.get('d').split('Z') if s.strip()]

def distance(point,loops):
    distances=[cv2.pointPolygonTest(loop,point,True) for loop in loops]
    sign=-1 if sum(d>0 for d in distances)%2 else 1
    return sign*min(map(abs,distances))

for path in sys.argv[1:]:
    print(path)
    svg={node.get('id'):node for node in ET.parse(path).iter()}
    for side in ('left','right'):
        brow=rings(svg['fill-A-brow-'+side])
        lash=rings(svg['fill-A-lash-'+side])
        for spacing in (.2,.05):
            length=covered=0.
            to_brow=to_lash=float('inf')
            for k,node in svg.items():
                if not k or not k.startswith('A-lid-'+side+'-'): continue
                r=float(node.get('stroke-width'))/2
                pts=coords(node.get('d'))
                for a,b in zip(pts,pts[1:]):
                    d=dist(a,b)
                    count=max(1,ceil(d/spacing))
                    length+=d
                    for j in range(count):
                        mid=tuple(p+(q-p)*(j+.5)/count for p,q in zip(a,b))
                        gap=distance(mid,brow)-r
                        if gap<=0: covered+=d/count
                        to_brow=min(to_brow,gap)
                        to_lash=min(to_lash,distance(mid,lash)-r)
            assert length>0
            print(side,spacing,*(round(v,3) for v in (length,covered,to_brow,to_lash)))
