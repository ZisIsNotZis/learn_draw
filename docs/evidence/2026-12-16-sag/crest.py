"""Compare the load line to the topmost visible garment at each abscissa."""
import sys
from xml.etree import ElementTree as ET
from collections import defaultdict
from source.full import figure as f

cloth = f.lower_parts()
edges = defaultdict(list)
for element in ET.parse(sys.argv[1]).iter():
    name = element.get('data-part')
    if name in cloth:
        for ring in element.get('d').split('Z'):
            points = [tuple(map(float,t.split(','))) for t in ring.split() if ',' in t]
            edges[name].extend(zip(points,points[1:]+points[:1]))


def levels(x,edges):
    for (a,y),(b,w) in edges:
        if min(a,b)<=x<max(a,b):
            yield y+(w-y)*(x-a)/(b-a)


far,near,hip = f.LAYOUT['lap_supports']
print('x   support   visible upper edge   surface   upper edges by layer')
for i in range(13):
    x = far[0]+(near[0]-far[0])*i/12
    v = (x-far[0])/(hip[0]-far[0])
    support = f.HEIGHT-f.lap_point(1,v)[1]
    top,name = min((y,k) for k,lines in edges.items() for y in levels(x,lines))
    layers = []
    for key in ('A-fold-cream','A-skirt-teal','A-skirt-front'):
        grid = cloth[key].grid
        rim = grid[0]+tuple(r[-1] for r in grid)+grid[-1][::-1]+tuple(r[0] for r in grid[::-1])
        path = [(a,f.HEIGHT-b) for a,b,z in rim]
        layers.append(round(min(levels(x,zip(path,path[1:])),default=float('inf')),1))
    print(round(x,1),round(support,1),round(top,1),name,*layers)
