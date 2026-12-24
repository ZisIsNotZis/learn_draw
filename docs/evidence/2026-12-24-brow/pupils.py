"""Visible centres from the pupil surfaces after depth resolution, without ink."""
from source.full import figure as f, assemble_full
from scripts.vector_visibility import visible_fragments, bbox, overlaps
from math import atan2,degrees

faces = assemble_full.scene_faces(f.build())
centres = []
for side in ('left','right'):
    key = 'A-pupil-'+side
    box = bbox([v for t,_,name in faces if name==key for v in t])
    local = [item for item in faces if overlaps(box,bbox(item[0]))]
    total = sx = sy = 0
    for ring,_,name in visible_fragments(local):
        if name != key:
            continue
        for a,b in zip(ring,ring[1:]+ring[:1]):
            cross = a[0]*b[1]-b[0]*a[1]
            total += cross
            sx += cross*(a[0]+b[0])
            sy += cross*(a[1]+b[1])
    x,y = sx/(3*total),f.HEIGHT-sy/(3*total)
    print(side,round(x,2),round(y,2))
    centres.append((x,y))
dx,dy = (b-a for a,b in zip(*centres))
print('span',round(dx,2),'slope in degrees',round(degrees(atan2(dy,dx)),2))
