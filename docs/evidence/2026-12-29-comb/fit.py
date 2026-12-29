"""Check temple, forelock and fringe together across the existing performance."""
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-facing'))
from clearance import test
for step in range(9):
    with patch.dict(f.LAYOUT,f.respond(step/8)):
        print(step,end=' ')
        ok=test(('A-hair-temple','A-hair-bangs','A-hair-underlock'))
        if '--strict' in sys.argv: assert ok
