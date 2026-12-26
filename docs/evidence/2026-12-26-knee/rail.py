"""Which supports move, and how does each change affect the facing edge?"""
from itertools import product
from pathlib import Path
from unittest.mock import patch
import sys
from source.full import figure as f

root = Path(sys.argv[1])
module = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/source/full/figure.py')
(x,y),near,hip = f.LAYOUT['lap_supports']
base = {}

def crossing(rail, station):
    # Follow only the loaded branch down to the turn, before the return
    # carries the same strand back across this vertical section.
    cuts = [f.HEIGHT-p[1]-(q[1]-p[1])*(station-p[0])/(q[0]-p[0])
            for p,q in zip(rail,rail[1:]) if q[0]<=station<p[0]]
    assert len(cuts)<=1, cuts
    return cuts[0] if cuts else None

for v in ('boundhem','drawknee','looseturn','kneesweep'):
    path = root/v/module
    exec(compile(path.read_text(),str(path),'exec'),vars(f))
    for dx,dy in product(range(-8,9,4),repeat=2):
        with patch.dict(f.LAYOUT,lap_supports=((x+dx,y+dy),near,hip)):
            parts = f.lower_parts()
            face = parts['A-fold-cream'].grid
            fixed = (tuple(row[0] for row in face),
                     *(parts[n].grid for n in ('A-skirt-teal','A-skirt-front','A-underskirt')))
            if v=='boundhem':
                base[dx,dy] = fixed
            assert fixed == base[dx,dy]
            turn = f.far_row()
            edge = [r[-1] for r in face[f.TRAIN_BEND-1:turn+1]]
            assert all(a[0]>b[0] for a,b in zip(edge,edge[1:]))
            # The second return opens inside the folded hem, across a pale rib.
            first = parts['A-far-reverse'].grid
            second = parts['A-inner-return'].grid
            widths = [b[0][0]-a[-1][0] for a,b in zip(first[-len(second):],second)]
            assert min(widths)>0
            print(v,dx,dy,round(edge[-1][0],2),*(round(h,2) if h else '-' for h in
                  (crossing(edge,x+dx+offset) for offset in (-122,-72,28))),
                  round(min(widths),2),flush=True)
