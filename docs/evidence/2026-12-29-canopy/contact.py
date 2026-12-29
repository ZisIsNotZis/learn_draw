from pathlib import Path
from unittest.mock import patch
import sys
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-facing'))
from clearance import test
for i in (0,8,4,1,2,3,5,6,7):
    with patch.dict(f.LAYOUT,f.respond(i/8)):
        print(i,f.orbit(-1),flush=True)
        assert test(('A-hair-lock-right','A-hair-lock-left','A-nose-plane','A-lip-plane','A-mouth','A-hair-fall-left','A-hair-fall-left-shade','A-hair-curl-left','A-hair-streamer','A-neck','A-hair-bangs','A-hair-temple','A-near-ear'))
