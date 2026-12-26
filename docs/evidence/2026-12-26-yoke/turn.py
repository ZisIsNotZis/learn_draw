"""Check the assembled temple against the face, hat and falling locks."""
from itertools import product
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-facing'))
from clearance import test

for yaw,roll,nod in product((29,32,35),(-2,1,4),(12,9,6)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll,nod=nod):
        print(yaw,roll,nod,flush=True)
        assert test(('A-hair-back','A-hair-temple','A-hair-bangs','A-hair-underlock','A-hair-fall-right',
                     'A-hair-fall-right-shade','A-hair-fall-right-rim'))
