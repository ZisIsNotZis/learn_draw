"""Distinguish a forelock covering the arm from a break in the arm surface."""
from pathlib import Path
import sys
from unittest.mock import patch
from itertools import product
from multiprocessing import Pool
from source.full import figure as f, assemble_full as a
from source.lines import Occluders, visible_runs_of_mark, densify
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-wind'))
from flow import check,span,front
def inspect(case):
    turn,step=case
    with patch.dict(f.LAYOUT,dict(f.respond(step/8),turn=turn)):
        scene=f.build()
        check(scene)
        pts=next(pts for key,_,_,_,pts in a.mark_geometry(scene) if key=='A-arm-side-1')
        faces=a.scene_faces(scene)
        free=visible_runs_of_mark(pts,Occluders([tri for tri in faces if tri[2]!=front]))
        shown=visible_runs_of_mark(pts,Occluders(faces))
        assert len(free)==1 and shown[-1][1]==free[-1][1],case
        start_loss=shown[0][0]-free[0][0]
        # At a tangent the hair can hide the first outer station.
        # The inner edge must still attach and the full wrist stay exposed.
        inner=next(p for k,_,_,_,p in a.mark_geometry(scene) if k=="A-arm-side0")
        assert visible_runs_of_mark(inner,Occluders(faces))==visible_runs_of_mark(
            inner,Occluders([tri for tri in faces if tri[2]!=front]))
        if step==0: assert start_loss==0
        if not step: assert len(shown)==2,case
        if step==8: assert shown==free,case
        samples=densify(pts)
        part=scene['parts'][front]
        cuff=scene['parts']['A-right-cuff']
        _,_,u,v=map(cuff.frame.support().local_to_world,cuff.outline)
        s=(4-3*step/8)/16
        target=[x+s*(y-x) for x,y in zip(u,v)]
        actual=[(x+y)/2 for x,y in zip(*part.grid[24])]
        assert max(abs(x-y) for x,y in zip(target[:2],actual[:2]))<1e-8
        return case,start_loss,[(round(f.HEIGHT-samples[i][1],1),round(f.HEIGHT-samples[j][1],1)) for i,j in shown],tuple(round(x,1) for x in span([part],f.HEIGHT-655))
if __name__=='__main__':
    with Pool(4) as pool:
        for record in pool.map(inspect,sorted(set(product(range(26,37),(0,8)))|set(product((26,31,36),range(1,8))))):
            print(record)
