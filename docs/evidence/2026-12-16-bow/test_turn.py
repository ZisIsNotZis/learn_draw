"""At a flat U-turn, each rail must advance with the centre of the fabric."""
from source.parts import bow

parts, _, meta = bow.build()
rows = parts["A-bow-ribbon"].grid
failed = False
for piece in (3, 7):
    lo, hi = meta["spans"][piece]
    progress = []
    for i, (a, b) in enumerate(zip(rows, rows[1:])):
        t = meta["count"] / (len(rows) - 1)
        if not lo < i*t < (i+1)*t < hi:
            continue
        deltas = [(q[0]-p[0], q[1]-p[1]) for p, q in zip(a, b)]
        x, y = (sum(c)/len(c) for c in zip(*deltas))
        progress.extend((x*dx+y*dy)/(x*x+y*y) for dx, dy in deltas)
    print(piece, len(progress), round(min(progress), 4))
    failed |= min(progress) <= 0
if failed:
    raise SystemExit("inner edge runs backwards")
