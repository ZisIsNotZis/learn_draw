"""Measure the projected separation of the two sewn edges at every knot."""
from source.full import figure as f
from unittest.mock import patch
import sys

def edge(part):
    return [(row[0][0],f.HEIGHT-row[0][1]) for row in part.grid]

def at(points,y):
    for (a,b),(c,d) in zip(points,points[1:]):
        if b<=y<=d:
            return a+(c-a)*(y-b)/(d-b)
    raise AssertionError(y)

base = f.LAYOUT["lap_supports"]
for i in range(3):
    for delta in (-8,0,8):
        supports = list(base)
        x,y = supports[i]
        supports[i] = x,y+delta
        with patch.dict(f.LAYOUT,lap_supports=supports):
            parts = f.lower_parts()
            outer,inner = (edge(parts[k]) for k in ("A-fold-cream","A-skirt-teal"))
            # A difference of linear interpolants attains its extrema at a knot.
            levels = {y for x,y in outer+inner if supports[0][1]<=y<=f.HEIGHT}
            levels.add(f.HEIGHT)
            offsets = [at(outer,y)-at(inner,y) for y in levels]
            if not delta and not i:
                print("signed edge mismatch",min(offsets),max(offsets))
            if "--joined" in sys.argv:
                assert outer==inner
