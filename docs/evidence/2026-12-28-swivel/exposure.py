"""Measure post-depth arm and cuff areas before ink and lighting."""
from source.full import figure as f, assemble_full as a
from scripts.vector_visibility import visible_fragments,bbox,overlaps
from unittest.mock import patch

def area(poly):
    return abs(sum(x*v-y*u for (x,y,_),(u,v,_) in zip(poly,poly[1:]+poly[:1])))/2

def expose():
    faces=a.scene_faces(f.build())
    keys=('A-left-sleeve','A-left-cuff','A-far-arm')
    rect=bbox([pt for tri,_,k in faces if k in keys for pt in tri])
    near=[t for t in faces if overlaps(bbox(t[0]),rect)]
    fragments=list(visible_fragments(near))
    for key in keys:
        total=sum(area(t) for t,_,k in near if k==key)
        shown=sum(area(t) for t,_,k in fragments if k==key)
        print(key,round(shown),round(total),flush=True)
        assert 0<shown<=total+1e-5

if hasattr(f,'far_chain'):
    for swivel in (0,45,75,90):
        with patch.dict(f.LAYOUT,swivel=swivel):
            print('swivel',swivel)
            expose()
else:
    expose()
