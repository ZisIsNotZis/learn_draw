"""Which layers interrupt the path from the far sleeve to the lap?"""
from source.full import figure, assemble_full
from scripts.vector_visibility import visible_fragments, bbox, overlaps
from collections import Counter

scene = figure.build()
faces = assemble_full.scene_faces(scene)
watch = ('A-left-sleeve','A-left-cuff','A-far-arm')
box = bbox([p for tri,_,k in faces if k in watch for p in tri])
local = [(tri,c,k) for tri,c,k in faces if overlaps(box,bbox(tri))]
for drop in (set(), {'A-bow-ribbon'}, set(figure.lower_parts()),
             set(figure.lower_parts())|{'A-bow-ribbon'}, {k for _,_,k in local if k not in watch}):
    areas = Counter()
    rows = []
    for poly,_,k in visible_fragments([t for t in local if t[2] not in drop]):
        if k not in watch:
            continue
        area = abs(sum(x*v-y*u for (x,y,_),(u,v,_) in zip(poly,poly[1:]+poly[:1])))/2
        areas[k] += area
        if k == watch[-1] and area > 1e-6:
            rows.extend(figure.HEIGHT-y for _,y,_ in poly)
    print(len(drop),'A-bow-ribbon' in drop,*(round(areas[k],1) for k in watch),
          round(min(rows),1), round(max(rows),1), flush=True)
