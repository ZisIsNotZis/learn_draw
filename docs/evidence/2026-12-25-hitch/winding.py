"""Check for projected reversals of the smooth apron on the loaded side."""
from source.full import figure as f
from source.parts.frames import face_normal_z
from itertools import product
from unittest.mock import patch
import sys
far,knee,(x,y)=f.LAYOUT['lap_supports']
failures=[]
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        parts=f.lower_parts()
        axis=f.belt(.5,1)[0]
        flips={name:sum(face_normal_z(*t)<=0 for t,_,_ in parts[name].faces()
                        if max(q[0] for q in t)>axis)
               for name in ('A-skirt-front','A-fold-mint','A-fold-shadow')}
        print(dx,dy,flips)
        if '--negative' not in sys.argv: assert not any(flips.values())
        failures.append(flips['A-skirt-front'])
if '--negative' in sys.argv:
    assert max(failures)>0
