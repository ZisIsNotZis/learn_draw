"""Check both seams, the turned binding and its occluders at every chest turn."""
from pathlib import Path
import sys
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-26-facing"))
from clearance import test
from source.full import figure as f, assemble_full as a
from source.lines import Occluders,visible_runs_of_mark,densify
from source.parts.frames import face_normal_z

for turn in (31,26,36,27,28,29,30,32,33,34,35):
    with patch.dict(f.LAYOUT,turn=turn):
        scene=f.build()
        parts=scene["parts"]
        shirt=parts["A-bodice-upper"]
        names=["A-bodice-upper","A-bow-ribbon"]
        for side,start,end in (("far",3,7),("near",9,14)):
            name="A-blouse-fall-"+side
            names.append(name)
            panel=parts[name]
            assert panel.grid[0]==shirt.grid[10][start:end+1]
            assert all(face_normal_z(*tri)>0 for tri,_,_ in panel.faces())
        assert all(face_normal_z(*tri)>0 for tri,_,_ in shirt.faces())
        faces=a.scene_faces(scene)
        occ=Occluders(faces)
        path=tuple(row[8] for row in shirt.grid)
        runs=visible_runs_of_mark(path,occ)
        points=densify(path)
        print(turn,[(round(f.HEIGHT-points[i][1]),round(f.HEIGHT-points[j][1])) for i,j in runs],flush=True)
        assert test(tuple(names))
        assert len(runs)==1
        lo,hi=runs[0]
        def exposed_without(owner,point):
            others=Occluders([t for t in faces if t[2]!=owner])
            return not others.occluded(*point)
        assert lo>0 and hi<len(points)-1
        assert exposed_without("A-bow-ribbon",points[lo-1])
        assert exposed_without("A-waist-band",points[hi+1])
        for name,_,_,line,_ in scene["sheet_marks"]:
            if name in ("A-blouse-fall-near-gather","A-blouse-fall-far-gather"):
                assert visible_runs_of_mark(line,occ),name
