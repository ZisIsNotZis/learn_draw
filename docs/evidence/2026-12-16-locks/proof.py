"""Local orientation and attachment checks on the swept hair."""
from source.full import figure

parts = figure.build()["parts"]
for name, part in parts.items():
    if not name.startswith("A-hair-") or name in ("A-hair-back","A-hair-bangs"):
        continue
    grid = part.grid
    if name.endswith("-shade"):
        assert [r[0] for r in grid] == [r[-1] for r in parts[name[:-6]].grid]
    for (a,b),(c,d) in zip(grid,grid[1:]):
        for p,q,r in ((a,b,c),(c,b,d),(a,b,d),(a,d,c)):
            assert (q[0]-p[0])*(r[1]-p[1]) > (q[1]-p[1])*(r[0]-p[0]), name
fan = parts["A-hair-fall-left"].grid
root = parts["A-hair-streamer"].grid[0]
assert all(abs(a+b-2*c)<1e-9 for a,b,c in zip(*root,fan[len(fan)//2][-1]))
print("side hair orientation, shared seams and wind lock root OK")
