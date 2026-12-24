"""Check whether the loose reverse still faces the viewer between the two turns."""
from itertools import product
from unittest.mock import patch
from source.full import figure as f
from source.parts.frames import face_normal_z

far,(x,y),hip=f.LAYOUT["lap_supports"]
for dx,dy in product((-12,-6,0,6,12),(-8,0,8)):
    with patch.dict(f.LAYOUT,lap_supports=(far,(x+dx,y+dy),hip)):
        band=f.lower_parts()["A-underskirt"]
        swaps=[[],[]]
        for i,(tri,_,_) in enumerate(band.faces()):
            row,col=divmod(i//2,len(band.grid[0])-1)
            # Stay between the two material stations, excluding the end caps.
            if col/64 < f.APRON_KNEE or (col+1)/64 > f.APRON_LOOP:
                continue
            reverse=row>=8
            normal=face_normal_z(*tri)
            if (normal>0)==reverse:
                swaps[reverse].append(col)
        print(dx,dy,*(len(group) for group in swaps),sorted(set(swaps[1])))
