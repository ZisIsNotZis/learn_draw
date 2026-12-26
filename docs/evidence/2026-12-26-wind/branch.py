"""Does the earlier shoulder fork reach below the current cuff? No rendering."""
from pathlib import Path
from source.full import figure as f
from unittest.mock import patch

model = Path(f.__file__)
source = model.read_text()
# The archived fork patch has a line-number-only insertion. Re-anchor
# by the receiving loop so a later drawing cannot silently misplace it.
old = Path(__file__).resolve().parents[1]/'2026-12-25-fork/fork.patch'
lines = [line[1:] for line in old.read_text().splitlines() if line.startswith('+') and not line.startswith('+++')]
anchor = '        for j, tone in enumerate((HAIR_LIT, HAIR_SHADE) if shaded else (HAIR_LIT,)):'
assert source.count(anchor)==1 and len(lines)==50
src = source.replace(anchor,'\n'.join([*lines[:-1],anchor]))
src = src.replace(next(s for s in source.splitlines() if s.startswith('    "hair-locks":')),lines[-1])
base = {}
for fork in (False,True):
    if fork:
        exec(compile(src,str(model),'exec'),vars(f))
    for yaw in range(26,37):
        with patch.dict(f.LAYOUT,turn=yaw):
            parts = f.build()['parts']
            stations = parts['A-hair-underlock'].grid[24:]
            if not fork:
                base[yaw] = stations
                continue
            assert stations==base[yaw]
            tip = parts['A-hair-underlock-tip'].grid
            print(yaw,round(max(f.HEIGHT-y for row in tip for _,y,_ in row),2))
