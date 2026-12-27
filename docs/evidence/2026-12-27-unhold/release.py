"""Exercise the actual reaching pose and compare the shared grip rig."""
from concurrent.futures import ProcessPoolExecutor
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from math import dist
from pathlib import Path
import runpy
from unittest.mock import patch
from source.full import figure as f

folder=Path(__file__).resolve().parents[1]/"2026-12-16-hand"

def check(case):
    turn,dx,dy=case
    far,knee,(x,y)=f.LAYOUT['lap_supports']
    with patch.dict(f.LAYOUT,turn=turn,lap_supports=(far,knee,(x+dx,y+dy)),
                    seat_depth=f.LAYOUT['seat_depth']-dx):
        with redirect_stdout(StringIO()):
            runpy.run_path(str(folder/'proof.py'))
            data=runpy.run_path(str(folder/'visibility.py'))
        scene=data['scene']
        parts=scene['parts']
        assert not any('grip' in mark[0] for mark in scene['sheet_marks'])
        root=f.TRAIN_BEND+5
        edge=parts['A-skirt-teal'].grid[root][-1]
        shoulder,elbow,wrist=f.arm_chain()
        with patch.dict(f.LAYOUT,reaching=False):
            base,rest,heel=f.arm_chain()
            rail=f.lower_parts()['A-skirt-teal'].grid
            assert shoulder==base and dist(heel,wrist)>f.chest()[1]
            assert abs(dist(base,rest)-dist(shoulder,elbow))<1e-7
            assert abs(dist(rest,heel)-dist(elbow,wrist))<1e-7
            assert edge[0]<rail[root][-1][0] and edge[2]<rail[root][-1][2]
            assert edge[1]==rail[root][-1][1]
            assert rail[f.TRAIN_BEND+1]==parts['A-skirt-teal'].grid[f.TRAIN_BEND+1]
        actual=data['actual']
        for key in ['A-hand','A-thumb']+[f'A-finger-{i}' for i in range(1,5)]:
            # Full projected area excludes hidden overlaps even among digits.
            total=sum(abs((b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]))/2
                      for (a,b,c),_,_ in parts[key].faces())
            assert total>0 and abs(actual[key]-total)<1e-6,(case,key,actual[key],total)
        runs=data['runs']
        arm,hand,little=[runs[n] for n in ('A-arm-side-1','A-hand-side-1','A-finger-4-side-1')]
        assert len(arm)==len(hand)==len(little)==1
        assert arm[0][1]==hand[0][0] and hand[0][1]==little[0][0]
        return case,round(dist(wrist,heel),2),round(dist(elbow,rest),2)

if __name__=='__main__':
    with ProcessPoolExecutor(3) as pool:
        for result in pool.map(check,product((31,26,36),(0,-8,8),(0,-8,8))):
            print(result,flush=True)
