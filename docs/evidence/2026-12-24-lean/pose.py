"""Test the shoulder translation and separate real openings from missing ink."""
import sys
from pathlib import Path
from unittest.mock import patch
from math import atan2,degrees,dist
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-24-rib"))
from section import measure,f,assemble_full,Occluders,visible_runs_of_mark

def midpoint(row):
    return tuple((a+b)/2 for a,b in zip(row[0],row[-1]))

def inspect(turn):
    with patch.dict(f.LAYOUT,turn=turn):
        data=measure(turn,allow_split=True)
        if "--negative" in sys.argv:
            assert set(data["hits"])<= {"A-left-sleeve"}
            if turn==34:
                assert data["hits"].get("A-left-sleeve",0)>0
        else:
            assert not data["hits"],(turn,data["hits"])
        scene=f.build()
        parts=scene["parts"]
        shirt=parts["A-bodice-upper"].grid
        shoulder,hip=map(midpoint,(shirt[0],shirt[-1]))
        angle=degrees(atan2(shoulder[0]-hip[0],shoulder[1]-hip[1]))
        points=next(pts for name,_,_,pts,_ in scene["sheet_marks"]
                    if name=="A-blouse-placket")
        faces=assemble_full.scene_faces(scene)
        without_bow=Occluders([tri for tri in faces if tri[2]!="A-bow-ribbon"])
        remaining=visible_runs_of_mark(points,without_bow)
        if len(remaining)>1:
            # At a deep turn the sleeve also projects into the opening.
            exposed=Occluders([tri for tri in faces
                               if tri[2] not in ("A-bow-ribbon","A-left-sleeve")])
            assert len(visible_runs_of_mark(points,exposed))==1
        owners={"A-bow-ribbon"}
        if data["hits"] and "--negative" in sys.argv:
            owners.add("A-left-sleeve")
        bow=Occluders([tri for tri in faces if tri[2] in owners])
        visible=visible_runs_of_mark(points,Occluders(faces))
        bow_runs=visible_runs_of_mark(points,bow)
        # Attribute each interruption independently of the two end caps.
        gaps=[(a[1]+1,b[0]-1) for a,b in zip(visible,visible[1:])]
        for start,end in gaps:
            assert all(end<i or start>j for i,j in bow_runs),(turn,gaps,bow_runs)
        assert parts["A-hand"].grid[0]==parts["A-arm"].grid[-1]
        with patch.dict(f.LAYOUT,f.lean(f.LAYOUT,-.5)):
            old=f.build()["parts"]
        for key in ("A-hand","A-skirt-front","A-skirt-teal"):
            assert parts[key].grid==old[key].grid
        base=old["A-bodice-upper"].grid
        assert base[-1]==shirt[-1]
        dx=.5*(f.LAYOUT["collar_right"][0][0]-f.LAYOUT["collar_left"][0][0])
        for a,b in zip(base[0],shirt[0],strict=True):
            assert dist((a[0]+dx,a[1]),b[:2])<1e-9
        for side in ("left","right"):
            key="A-"+side+"-cuff"
            def world(cuff):
                return [cuff.frame.support().local_to_world(p) for p in cuff.outline]
            col=0 if side=="left" else -1
            a,b=base[0][col],shirt[0][col]
            p,q=world(old[key]),world(parts[key])
            # The shared terminal section follows the arm in projection.
            assert abs(dist(a[:2],midpoint(p[:2])[:2])-
                       dist(b[:2],midpoint(q[:2])[:2]))<1e-8
            cap=parts["A-"+side+"-sleeve"]
            for point in q[:2]:
                assert min(dist(point,v) for v in world(cap))<1e-8
        print(turn,round(angle,2),len(data["opening"])//2,len(remaining),flush=True)

for turn in range(26,37):
    inspect(turn)
