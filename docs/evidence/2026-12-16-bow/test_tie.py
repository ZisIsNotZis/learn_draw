"""Perturb one or both collar leaves and recover the motion of the whole ribbon."""
import math
import sys
from unittest.mock import patch
from source.full import figure


def points():
    scene = figure.build()
    part = scene["parts"]["A-bow-ribbon"]
    yield part.anchors["knot"][0]
    for row in part.grid:
        yield from row
    for _, owner, _, line, _ in scene["sheet_marks"]:
        if owner == part.name:
            yield from line


def span():
    return figure.LAYOUT["collar_right"][1][0] - figure.LAYOUT["collar_left"][1][0]


base = list(points())
width = span()
kx, ky, _ = base[0]
for sides in (("left",), ("right",), ("left", "right")):
    moved = {"collar_" + side: tuple((x + 12, y - 6) for x, y in figure.LAYOUT["collar_" + side])
             for side in sides}
    with patch.dict(figure.LAYOUT, moved):
        scale = span() / width if "--fit" in sys.argv else 1
        for (x, y, z), point in zip(base, points(), strict=True):
            expected = (kx + 6 * len(sides) + (x - kx) * scale,
                        ky + 3 * len(sides) + (y - ky) * scale, z)
            assert math.dist(point, expected) < 1e-8
print(len(base), "stations follow the collar")
