"""Follow the same three material samples through two independent posture sweeps."""
from itertools import product
from pathlib import Path
import sys
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-border'))
from motion import sample,garment
from source.full import figure as f
from source.parts.frames import face_normal_z

base=garment()
anchors=sample(base)
print([(base[i][2],base[i][1]) for i,_ in anchors])
far,knee,hip=f.LAYOUT['lap_supports']
for joint,moves in [('knee',product((-12,-6,0,6,12),(-8,0,8))),('hip',product((-8,0,8),repeat=2))]:
    for dx,dy in moves:
        k=joint=='knee'
        x,y=knee if k else hip
        at=(x+dx,y+dy)
        with patch.dict(f.LAYOUT,lap_supports=(far,at,hip) if k else (far,knee,at),
                        seat_depth=f.LAYOUT['seat_depth']-(0 if k else dx)):
            moved=garment()
            result=sample(moved,anchors)
            assert len(moved)==len(base)
            assert all(hit for _,_,hit,_ in result)
            assert [c for _,_,_,c in result]==[f.BORDER_BLUE,f.PALE_BLUE,f.BORDER_BLUE]
            assert result[0][1]<result[1][1]<result[2][1]
            assert all(moved[i][2]=='A-underskirt' for i,w in anchors)
            assert face_normal_z(*moved[anchors[1][0]][0])<0
            # Verify a single connected stripe by shared material edges.
            band=f.lower_parts()['A-underskirt']
            cells={divmod(i//2,64) for i,(_,c,_) in enumerate(band.faces()) if c==f.BORDER_BLUE}
            stack=[cells.pop()]
            while stack:
                i,j=stack.pop()
                linked=cells.intersection(((i+1,j),(i-1,j),(i,j-1),(i,j+1)))
                stack.extend(linked)
                cells-=linked
            assert not cells
            print(joint,dx,dy,[(a,b) for a,b,_,_ in result],flush=True)
