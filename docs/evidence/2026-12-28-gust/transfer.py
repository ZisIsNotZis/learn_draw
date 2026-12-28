"""An updraft raises the free ends while conserving the streamer and its branch seams."""
from pathlib import Path
from itertools import combinations
from unittest.mock import patch
import sys, math
from source.full import figure as f
from source.parts.frames import face_normal_z
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'2026-12-26-facing'))
from clearance import test
sys.path.insert(0,str(root/'2026-12-16-gaze'))
from containment import crosses,edges

def centre(row):
    return f.lerp2(row[0],row[-1],.5)
def lengths(g):
    return [math.dist(centre(a),centre(b)) for a,b in zip(g,g[1:])]
def outline(grid):
    return [f.Point(x,y) for x,y,_ in [r[0] for r in grid]+[r[-1] for r in grid[::-1]]]
ref=f.build()['parts']
for angle in (0,5,10,15,20,25,30):
    with patch.object(f,'UPDRAFT',angle):
        parts=f.build()['parts']
        def hair(k): return parts['A-hair-'+k].grid
        wave=hair('streamer')
        assert wave[0][:2]==hair('fall-left')[-1]
        assert wave[0][1:]==hair('fall-left-shade')[-1]
        assert wave[-1][:2]==hair('loop')[0] and wave[-1][1:]==hair('wisp')[0]
        assert ref['A-hat-brim-under'].grid[0]==parts['A-hat-brim-under'].grid[0]
        assert parts['A-hand'].grid==ref['A-hand'].grid
        assert parts['A-bow-ribbon'].anchors==ref['A-bow-ribbon'].anchors
        bow=parts["A-bow-ribbon"].grid
        oldbow=ref["A-bow-ribbon"].grid
        if angle:
            assert all(centre(bow[k])[1]>centre(oldbow[k])[1] for k in (0,-1))
            assert wave[-1][1][1]>ref["A-hair-streamer"].grid[-1][1][1]
            assert parts["A-waist-wing"].grid[8][0][1]>ref["A-waist-wing"].grid[8][0][1]
        print(angle,flush=True)
        rims=[]
        for name in ('streamer','wisp','loop'):
            grid=hair(name)
            k='A-hair-'+name
            old=ref[k].grid
            assert max(abs(a-b) for a,b in zip(lengths(grid),lengths(old),strict=True))<1e-7
            assert all(face_normal_z(*t)<0 for t,_,_ in parts[k].faces())
            rim=outline(grid)
            assert not any(crosses(a,b) for a,b in combinations(edges(rim),2)),k
            rims.append(rim)
            print(name,tuple(round(v,1) for v in centre(grid[-1])),flush=True)
        for one,two in combinations(rims,2):
            assert not any(crosses(a,b) for a in edges(one) for b in edges(two)),angle
        assert test(('A-right-sleeve','A-hair-back','A-hair-temple','A-hair-underlock',
                     'A-hair-fall-right','A-hair-fall-right-rim','A-hair-fall-right-shade',
                     'A-bow-ribbon','A-hair-streamer','A-hair-wisp','A-hair-loop','A-waist-wing'))
