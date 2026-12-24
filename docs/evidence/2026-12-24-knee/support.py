"""Check that the projected crest follows a moving knee with the far fan held open."""
from unittest.mock import patch
from source.full import figure as f,assemble_full
from source.lines import Occluders,densify,visible_runs_of_mark
from source.parts.frames import face_normal_z
from hashlib import sha256
import sys,json
def screen(p):
    return (round(p[0],2),round(f.HEIGHT-p[1],2))

far,near,hip=f.LAYOUT['lap_supports']
pairs=[]
for offset in (-12,0,12):
    knee=(near[0]+offset,near[1])
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,hip)):
        parts=f.lower_parts()
        panel=parts['A-skirt-front']
        assert all(face_normal_z(*tri)>0 for tri,_,_ in panel.faces())
        edge=panel.grid[-1]
        crown=max(edge[:len(edge)//2],key=lambda p:p[1])
        pairs.append([screen(edge[0]),screen(crown)])
        print(knee,*pairs[-1],file=sys.stderr)
scene=f.build()
occluders=Occluders(assemble_full.scene_faces(scene))
def digest(x):
    return sha256(repr(x).encode()).hexdigest()
grids={k:digest(p.grid) for k,p in scene['parts'].items() if hasattr(p,'grid')}
marks={}
for name,owner,weight,points,color in scene['sheet_marks']:
    marks[name]=digest((owner,weight,points,color))
    if name.startswith('A-skirt-pull-') or name=='A-skirt-hem-trim':
        knots=densify(points)
        runs=visible_runs_of_mark(points,occluders)
        print(name,[(screen(knots[a]),screen(knots[b])) for a,b in runs],file=sys.stderr)
        assert runs
print(json.dumps(dict(grids=grids,marks=marks,pairs=pairs)))
