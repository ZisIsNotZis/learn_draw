"""Check whether the outer eyelash ridge actually breaks the temple silhouette."""
from source.full import figure as f,assemble_full
from scripts.vector_visibility import visible_fragments,subtract_convex,bbox,overlaps
from unittest.mock import patch

def area(r):
    return abs(sum(x*v-y*u for (x,y,_),(u,v,_) in zip(r,r[1:]+r[:1])))/2

with patch.dict(f.LAYOUT,head_turn=29,eye_roll=4):
    faces=assemble_full.scene_faces(f.build())
    key='A-lash-right'
    lash=[t for t,_,k in faces if k==key]
    rect=bbox([q for t in lash for q in t])
    face=[t for t,_,k in faces if k=='A-face' and overlaps(rect,bbox(t))]
    def excess(tris):
        pieces=tris
        for t in face:
            pieces=[q for p in pieces for q in (subtract_convex(p,t) if overlaps(bbox(t),bbox(p)) else [p])]
        return sum(map(area,pieces))
    local=[entry for entry in faces if overlaps(rect,bbox(entry[0])) and max(q[2] for q in entry[0])>=.38-1e-6]
    shown=[t for t,_,k in visible_fragments(local) if k==key]
    print('ridge beyond cheek, visible beyond cheek',excess(lash),excess(shown))
