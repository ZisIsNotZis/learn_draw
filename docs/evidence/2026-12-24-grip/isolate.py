"""Require an exact flat-colour control, including identical strokes."""
from pathlib import Path
import sys

shadow, light = (Path(p).read_bytes() for p in sys.argv[1:])
assert shadow != light
pink, skin = b'#d6aec2', b'#f2e3d3'
rows = shadow.splitlines(keepends=True)
digits = [i for i, line in enumerate(rows) if b'id="fill-A-finger-' in line]
assert len(digits) == 4
for i in digits:
    assert rows[i].count(pink) == 1
    rows[i] = rows[i].replace(pink, skin)
assert b''.join(rows) == light
print('Only the four finger fills changed')
