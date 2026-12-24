"""Check the contact stroke centre against stricter depth at every pose."""
from itertools import product
from unittest.mock import patch
from source.full import figure as f,assemble_full
from source import lines
from scripts.vector_visibility import bbox,overlaps

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        scene=f.build()
        faces=assemble_full.scene_faces(scene)
        found=[]
        for name,key,_,_,points in assemble_full.mark_geometry(scene):
            if key!='A-near-ear': continue
            found.append(name)
            box=bbox(points)
            z=points[0][2]
            local=[face for face in faces if overlaps(box,bbox(face[0])) and
                   max(p[2] for p in face[0])>=z-1e-6]
            occ=lines.Occluders(local)
            samples=lines.densify(points)
            runs=lines.visible_runs(samples,occ)
            with patch.object(lines,'DEPTH_TOLERANCE',1e-5):
                leak=sum(occ.occluded(*p) for i,j in runs for p in samples[i:j+1])
            print(yaw,roll,name,leak,runs)
            assert leak==0
        assert found==['A-near-ear-contact-0'] and runs
