"""Check the loaded knee through the lower garment as supports move."""
from unittest.mock import patch
from source.full import figure as f
from source.lines import Occluders, visible_runs_of_mark, densify
from itertools import product
far,knee,hip=f.LAYOUT['lap_supports']
for dx,ox,oy in [(i,0,0) for i in range(-12,13)]+[(0,x,y) for x,y in product((-8,0,8),repeat=2) if x or y]:
    supports=far,(knee[0]+dx,knee[1]),(hip[0]+ox,hip[1]+oy)
    with patch.dict(f.LAYOUT,lap_supports=supports,seat_depth=f.LAYOUT['seat_depth']-ox):
        pieces=f.lower_parts()
        marks={n:p for n,k,_,p,_ in f.lap_marks(pieces)}
        ridge=marks['A-skirt-ridge']
        drop=marks['A-skirt-valley-knee']
        assert drop[0]==ridge[-1]
        # The lower garment is the only possible opaque cover at this knot.
        oc=Occluders([face for part in pieces.values() for face in part.faces()
                      if any(p[1]>=f.HEIGHT-900 for p in face[0])])
        spans=visible_runs_of_mark(ridge,oc)
        exposed=spans[-1][-1]==len(densify(ridge))-1 and not oc.occluded(*drop[0])
        print(dx,ox,oy,len(spans),int(exposed),round(drop[0][0],1),flush=True)
