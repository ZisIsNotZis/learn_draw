"""Are lights crossing either limb? How long are palm and free digit in projection?"""
from math import dist
from unittest.mock import patch
from source.full import figure as f
from scripts.articulated_construction import triangulate_polygon
from scripts.vector_visibility import bbox,overlaps,_positive_area_overlap

lights=[]
for item in f.stream_lights():
    for tri in triangulate_polygon(tuple(f.Point(x,f.HEIGHT-y) for x,y in item['rim'])):
        poly=tuple((p.u,p.v) for p in tri)
        lights.append((bbox(poly),poly,item['name']))
def centre(row):
    return tuple(sum(p[k] for p in row)/len(row) for k in (0,1))
def extent(grid):
    points=list(map(centre,grid))
    return sum(map(dist,points,points[1:]))
def inspect(label):
    s=f.build()
    parts=s['parts']
    palm=parts['A-hand'].grid
    digit=parts['A-finger-2'].grid
    hits=set()
    for key in ('A-arm','A-far-arm','A-hand','A-thumb',*(f'A-finger-{i}' for i in range(1,5))):
        for tri,_,_ in parts[key].faces():
            rect=bbox(tri)
            for box,poly,name in lights:
                if overlaps(rect,box) and _positive_area_overlap(tri,poly):
                    hits.add((key,name))
    print(label,round(extent(palm),2),round(extent(digit),2),sorted(hits),flush=True)
    if label=='rest':
        assert not hits
inspect('rest')
for step in range(9):
    with patch.dict(f.LAYOUT,f.respond(step/8)):
        inspect(step)
