"""Compare the authored lines to both sewn edges before depth clipping."""
import math
from source.full import figure

scene = figure.build()
grid = scene["parts"]["A-bow-ribbon"].grid
marks = {name: pts for name, owner, _, pts, _ in scene["sheet_marks"]
         if owner == "A-bow-ribbon"}
for side, col in (("front", -1), ("back", 0)):
    points = marks["A-bow-ribbon-edge-" + side]
    errors = [math.dist(p, row[col]) for p, row in zip(points, grid, strict=True)]
    print(side, len(errors), min(errors), max(errors))
    if max(errors) > 1e-8:
        raise SystemExit("detached edge")
