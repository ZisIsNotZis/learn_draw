"""Test actual sleeve surfaces and attached hair against all facing directions."""
from pathlib import Path
from unittest.mock import patch
import sys
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-facing'))
from clearance import test
for turn in (31,26,36,27,28,29,30,32,33,34,35):
    with patch.dict(f.LAYOUT, turn=turn):
        print(turn,flush=True)
        assert test(('A-right-sleeve','A-hair-back','A-hair-temple','A-hair-underlock',
                     'A-hair-fall-right','A-hair-fall-right-rim','A-hair-fall-right-shade'))
