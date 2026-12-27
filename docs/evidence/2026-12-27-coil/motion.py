"""Check the new performance at both ends and through the transition."""
from itertools import combinations
from pathlib import Path
from unittest.mock import patch
import sys
from source.full import figure as f, assemble_full
from scripts.articulated_construction import triangulate_polygon
from scripts.vector_visibility import visible_fragments, overlaps, bbox
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import edges,crosses,inside

def area(r):
    return abs(sum(x*v-y*u for (x,y,_),(u,v,_) in zip(r,r[1:]+r[:1])))/2

def inspect():
    scene=f.build()
    p=scene['parts']
    assert set(p)==f.declared_parts()
    face=p['A-face'].outline
    for name in ['A-mouth','A-hair-bangs']+[f'A-{k}-{side}' for k in ('lash','brow','upper-lid') for side in ('left','right')]:
        ring=p[name].outline
        assert not any(crosses(a,b) for a,b in combinations(edges(ring),2)),name
        if name!='A-hair-bangs':
            assert all(inside(face,q) for q in ring),name
        triangulate_polygon(ring)
    faces=assemble_full.scene_faces(scene)
    def visible(key):
        base=[tri for tri,_,k in faces if k==key]
        rect=bbox([pt for tri in base for pt in tri])
        near=[t for t in faces if overlaps(bbox(t[0]),rect)]
        size=sum(area(tri) for tri in base)
        shown=sum(area(poly) for poly,_,k in visible_fragments(near) if k==key)
        assert size>0 and abs(size-shown)<1e-5,(key,shown,size)
        return size
    for side in ('left','right'):
        for key in ('glint','pupil'):
            name=f'A-{key}-{side}'
            assert all(inside(p['A-iris-'+side].outline,q) for q in p[name].outline)
            visible(name)
    return visible('A-mouth')

import math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-26-facing"))
from clearance import test
with patch.dict(f.LAYOUT,f.attention(0,0)):
    rest=f.arm_chain()

for step in reversed(range(5)):
    with patch.dict(f.LAYOUT,f.attention(0,step/4)):
        print(step,f.head_ring()[0],f.arm_chain(),flush=True)
        inspect()
        arm=f.arm_chain()
        assert math.dist(rest[2],arm[2])<1
        for i in (0,1):
            assert math.isclose(math.dist(*arm[i:i+2]),math.dist(*rest[i:i+2]))
        assert test()
        assert test(('A-right-sleeve','A-hair-back','A-hair-temple','A-hair-underlock',
                     'A-hair-fall-right','A-hair-fall-right-rim','A-hair-fall-right-shade',
                     'A-bodice-upper','A-bow-ribbon','A-blouse-fall-far','A-blouse-fall-near'))
