"""Test both occlusion directions across the hip support sweep."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
import runpy
from unittest.mock import patch
from source.full import figure as f

audit = Path(__file__).resolve().parent.parent/'2026-12-24-sleevewind'/'overlap.py'
far, knee, (x, y) = f.LAYOUT['lap_supports']
for dx, dy in product((0, -8, 8), repeat=2):
    with patch.dict(f.LAYOUT, lap_supports=(far, knee, (x+dx, y+dy)),
                    seat_depth=f.LAYOUT['seat_depth']-dx), redirect_stdout(StringIO()):
        data = runpy.run_path(str(audit))
        actual, bare = data['actual'], data['bare']
        freed = data['areas']({'A-hand'})
    covered = sum(freed[n]-actual[n] for n in data['cloth'])
    hidden = bare['A-finger-1']-actual['A-finger-1']
    print(dx, dy, round(covered, 2), round(hidden, 2))
    assert covered > 0 and hidden > 0
    for part in ('A-arm', 'A-hand', 'A-thumb'):
        assert abs(bare[part]-actual[part]) < .01, part
