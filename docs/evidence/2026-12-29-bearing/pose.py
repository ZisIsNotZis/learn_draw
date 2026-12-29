from pathlib import Path
from unittest.mock import patch
import sys
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-facing'))
from clearance import test
for i in (0,8,4,1,2,3,5,6,7):
    with patch.dict(f.LAYOUT,f.respond(i/8)):
        print(i,f.near_joint(),flush=True)
        assert test(('A-hair-temple','A-hair-bangs','A-hair-underlock','A-neck','A-right-sleeve','A-right-cuff'))
