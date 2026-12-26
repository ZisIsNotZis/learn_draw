"""Compare all projected cloth-cell orientations before and after the loaded drop."""
from itertools import product
from unittest.mock import patch
from source.full import figure as f
from source.parts.frames import face_normal_z


def signs():
    pieces = f.lower_parts()
    assert pieces['A-skirt-front'].grid[-1]==pieces['A-underskirt'].grid[0]
    assert all(a[0][:2]==b[0][:2] for a,b in zip(
        pieces['A-fold-cream'].grid,pieces['A-skirt-teal'].grid,strict=True))
    return {k:tuple(face_normal_z(*t) for t,_,_ in part.faces()) for k,part in pieces.items()}


far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        with patch.object(f,'ELBOW_EASE',0.):
            base=signs()
        after=signs()
        for k,prior in base.items():
            flips=sum(a!=0 and a*b<=0 for a,b in zip(prior,after[k],strict=True))
            assert not flips,(dx,dy,k,flips)
        print(dx,dy,'seam and winding')
