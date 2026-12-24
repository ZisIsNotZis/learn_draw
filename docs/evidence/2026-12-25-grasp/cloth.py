"""Compare native grids across replays, before depth removes the curled tips."""
from pathlib import Path
from itertools import product
from unittest.mock import patch
import sys
from source.full import figure as f

root = Path(sys.argv[1])
module = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/source/full/figure.py')
far,knee,(x,y) = f.LAYOUT['lap_supports']
pose = list(product((0,-8,8),repeat=2))
baseline = {}

def area(p,q,r):
    return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])

for key in ('seaglass','drawcloth','broadturn'):
    code = root/key/module
    exec(compile(code.read_text(),str(code),'exec'),vars(f))
    for dx,dy in pose:
        with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),
                        seat_depth=f.LAYOUT['seat_depth']-dx):
            parts = f.build()['parts']
        cloth = parts['A-skirt-teal'].grid
        hand = {k:p.grid for k,p in parts.items()
                if k.startswith(('A-hand','A-finger-','A-arm','A-thumb'))}
        if key=='seaglass':
            baseline[dx,dy] = cloth,hand
            continue
        old,control = baseline[dx,dy]
        assert hand==control
        changes = []
        for i,(a,b) in enumerate(zip(old,cloth)):
            for j,(p,q) in enumerate(zip(a,b)):
                if p==q:
                    continue
                assert j>=len(a)-3 and q[0]>p[0] and q[1:]==p[1:]
                changes.append((i,j,q[0]-p[0]))
        for i in range(len(old)-1):
            for j in range(len(old[0])-4,len(old[0])-1):
                if old[i][j:j+2]==cloth[i][j:j+2] and old[i+1][j:j+2]==cloth[i+1][j:j+2]:
                    continue
                def signs(grid):
                    a,b=grid[i][j:j+2]
                    c,d=grid[i+1][j:j+2]
                    return area(a,b,d),area(a,d,c)
                assert all(u*v>0 for u,v in zip(signs(old),signs(cloth)))
        print(key,dx,dy,len(changes),round(max(t[2] for t in changes),2))
