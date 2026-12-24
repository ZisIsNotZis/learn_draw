"""Follow a binding thread through the screen field in material coordinates."""
from itertools import product
from unittest.mock import patch
import numpy as np
from source.full import figure as f
from source.lines import Occluders

def inside(x, y, ring):
    return sum(a+(y-b)*(c-a)/(d-b) > x
               for (a,b),(c,d) in zip(ring, ring[1:]+ring[:1])
               if min(b,d) <= y < max(b,d)) % 2

far, knee, hip = f.LAYOUT["lap_supports"]
ring = list(f.stream_lights()[1]["rim"])
# Nearest free-edge station to the previous x475 section. Freeze its
# index before perturbing the knee so that it travels with the cloth.
edge = f.lower_parts()["A-underskirt"].grid[-1]
j = min(range(len(edge)), key=lambda k: abs(edge[k][0]-475))
print("station",j)
for dx, dy in product((-12,-6,0,6,12), (-8,0,8)):
    with patch.dict(f.LAYOUT, lap_supports=(far,(knee[0]+dx,knee[1]+dy),hip)):
        assert ring == list(f.stream_lights()[1]["rim"])
        parts = f.lower_parts()
        cloth = Occluders([face for part in parts.values() for face in part.faces()])
        grid = parts["A-underskirt"].grid
        a, b = np.array(grid[-1][j]), np.array(grid[-2][j])
        visible = [a+(b-a)*t for t in (np.arange(40)+.5)/40
                   if not cloth.occluded(*(a+(b-a)*t))]
        lit = sum(inside(x, f.HEIGHT-y, ring) for x,y,z in visible)
        print(dx, dy, round(float(a[0]),2), round(float(f.HEIGHT-a[1]),2), len(visible), lit)
