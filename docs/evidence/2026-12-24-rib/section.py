"""Compare cross sections and the exposed opening against a separately built control."""
from pathlib import Path
from unittest.mock import patch
import numpy as np
import json
import sys
from math import dist
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import bbox, overlaps, depth_plane, intersect
from source.full import figure as f, assemble_full
from source.lines import Occluders, densify, visible_runs_of_mark
from source.parts.frames import face_normal_z

def measure(turn, *, allow_split=False):
    with patch.dict(f.LAYOUT,turn=turn):
        scene=f.build()
        shirt=scene["parts"]["A-bodice-upper"]
        faces=assemble_full.scene_faces(scene)
        bounds=[(tri,name,bbox(tri),depth_plane(tri)) for tri,_,name in faces
                if name!=shirt.name]
        vertices=np.asarray([item[0] for item in bounds])
        lo,hi=vertices.min(axis=1),vertices.max(axis=1)
        hits={}
        for tri,_,_ in shirt.faces():
            assert face_normal_z(*tri)>0
            box=bbox(tri)
            # Reject disjoint boxes in all three axes before polygon clipping.
            ids=np.flatnonzero(((hi>=np.min(tri,axis=0)) &
                                (lo<=np.max(tri,axis=0))).all(axis=1))
            for idx in ids:
                other,name,rect,plane=bounds[idx]
                if plane and overlaps(box,rect):
                    if intersect(tri,other,plane):
                        hits[name]=hits.get(name,0)+1
        mark=next(points for name,_,_,points,_ in scene["sheet_marks"]
                  if name=="A-blouse-placket")
        runs=visible_runs_of_mark(mark,Occluders(faces))
        assert runs and (allow_split or len(runs)==1),(turn,runs)
        samples=densify(mark)
        endpoints=[(round(samples[i][0],2),round(f.HEIGHT-samples[i][1],2))
                   for run in runs for i in run]
        grid=shirt.grid
        mid=grid[8]
        relief=mid[12][2]-(mid[0][2]+mid[-1][2])/2
        print(turn,round(relief,5),endpoints,hits,file=sys.stderr)
        return dict(hits=hits,rims=[grid[0],grid[-1],*[(row[0],row[-1]) for row in grid]],
                    middle=mid[12],relief=relief,opening=endpoints)

if __name__=="__main__":
    result={str(t):measure(t) for t in range(26,37)}
    if "--negative" in sys.argv:
        assert result["36"]["hits"].get("A-left-sleeve",0)>0
    else:
        assert not any(r["hits"] for r in result.values())
    if len(sys.argv)>1:
        control=json.loads(Path(sys.argv[1]).read_text())
        for t,now in result.items():
            old=control[t]
            for a,b in zip(old["rims"],now["rims"],strict=True):
                assert all(dist(p,q)<1e-10 for p,q in zip(a,b,strict=True))
            assert old["relief"]<0<now["relief"]
            assert now["opening"]!=old["opening"]
    print(json.dumps(result))
