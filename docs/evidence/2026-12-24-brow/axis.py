"""Resolve the pupil separation into orbital span and displacement within each eye."""
from itertools import product
from pathlib import Path
from unittest.mock import patch
import sys
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import inspect

def centre(p):
    # Opposite horizontal samples have the same local height. Their
    # midpoint cancels the linear cant without averaging the curved lid map.
    a,b = p.outline[0],p.outline[len(p.outline)//2]
    return (a.u+b.u)/2,f.HEIGHT-(a.v+b.v)/2

def delta(a,b):
    return tuple(round(y-x,3) for x,y in zip(a,b))

for yaw,roll in product((32,29,35),(1,-2,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        parts = f.build()['parts']
        errors = inspect(parts)
        if errors:
            print(yaw,roll,errors)
            assert '--reject' in sys.argv
            continue
        eyes = [f.orbit(s) for s in (-1,1)]
        pupils = [centre(parts['A-pupil-'+side]) for side in ('left','right')]
        shifts = [delta(o,p) for o,p in zip(eyes,pupils)]
        print(yaw,roll,delta(*eyes),*shifts,delta(*pupils))
        if '--shared' in sys.argv:
            assert shifts[0] == shifts[1]
