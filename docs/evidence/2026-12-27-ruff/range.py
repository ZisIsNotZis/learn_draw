"""Verify the hanging fronts retain their roots and the two returns stay visible."""
from itertools import product
from unittest.mock import patch
from source.full import figure as f,assemble_full
from source.lines import Occluders,visible_runs_of_mark,densify
from source.parts.frames import face_normal_z

for turn,welcome in product((26,31,36),(0.,.5,1.)):
    with patch.dict(f.LAYOUT,f.attention(welcome),turn=turn):
        scene=f.build()
        p=scene['parts']
        occ=Occluders(assemble_full.scene_faces(scene))
        for side,a,b in [('near',9,14),('far',3,7)]:
            name='A-blouse-fall-'+side
            panel=p[name]
            assert panel.grid[0]==p['A-bodice-upper'].grid[10][a:b+1]
            assert all(face_normal_z(*tri)>0 for tri,_,_ in panel.faces())
            marks={key:line for key,owner,_,line,_ in scene['sheet_marks']
                   if owner==name and key.endswith('-gather')}
            assert len(marks)==2
            for key,line in marks.items():
                runs=visible_runs_of_mark(line,occ)
                pts=densify(line)
                assert any(j>i for i,j in runs),(turn,welcome,key)
                print(turn,welcome,key,[(round(pts[i][0]),round(pts[j][0])) for i,j in runs])
