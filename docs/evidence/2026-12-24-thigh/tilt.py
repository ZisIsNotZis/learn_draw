"""Audit projected triangle orientation as the loaded knee rises and falls."""
from itertools import product
from unittest.mock import patch
from collections import Counter
from source.full import figure as f
from source.parts.frames import face_normal_z
far,knee,hip=f.LAYOUT["lap_supports"]
for dx,dy in product((-12,-6,0,6,12),(-8,0,8)):
    with patch.dict(f.LAYOUT,lap_supports=(far,(knee[0]+dx,knee[1]+dy),hip)):
        parts=f.lower_parts()
        bad=Counter(k for part in parts.values() for tri,_,k in part.faces()
                    if k!="A-underskirt" and face_normal_z(*tri)<=0)
        print(dx,dy,dict(bad))
