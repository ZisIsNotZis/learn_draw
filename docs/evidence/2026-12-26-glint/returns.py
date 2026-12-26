"""The second glint must also survive the real scene, not just its parent eye."""
from itertools import product
from pathlib import Path
from unittest.mock import patch
import sys
from source.full import figure as f, assemble_full as a
from scripts.vector_visibility import visible_fragments, overlaps, bbox
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import inside

def area(poly):
    return abs(sum(x*v-y*u for (x,y,_),(u,v,_) in zip(poly,poly[1:]+poly[:1])))/2

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT, head_turn=yaw, eye_roll=roll):
        scene=f.build()
        faces=a.scene_faces(scene)
        for side in ('left','right'):
            def name(part):
                return 'A-'+part+'-'+side
            def outline(part):
                return scene['parts'][name(part)].outline
            for point in outline('return'):
                assert inside(outline('eye'),point)
                assert inside(outline('iris'),point)
            keys={name(k) for k in ('glint','return','pupil')}
            box=bbox([pt for tri,_,k in faces if k in keys for pt in tri])
            local=[e for e in faces if max(pt[2] for pt in e[0])>=.372-1e-6
                   and overlaps(box,bbox(e[0]))]
            shown=list(visible_fragments(local))
            def sizes(polys):
                return {k:sum(area(t) for t,_,owner in polys if owner==k) for k in keys}
            before,after=sizes(local),sizes(shown)
            assert all(before[k]>0 and abs(after[k]-before[k])<1e-5 for k in keys)
            assert abs(9*after[name('glint')]-16*after[name('return')])<1e-5
            print(yaw,roll,side,round(after[name('glint')]+after[name('return')],4),flush=True)
