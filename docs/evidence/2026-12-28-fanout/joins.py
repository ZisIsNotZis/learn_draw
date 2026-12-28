"""Identity of the tuck, tension and binding knots at supported hip placements."""
from source.full import figure as f
from unittest.mock import patch
from itertools import product
from math import dist
far,knee,hip=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(hip[0]+dx,hip[1]+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        scene=f.build()
        p=scene['parts']
        g=p['A-skirt-front'].grid
        hem=p['A-underskirt'].grid
        assert g[-1]==hem[0]
        paths={key:line for key,_,_,line,_ in scene['sheet_marks']}
        assert paths['A-skirt-bias'][-1]==paths['A-skirt-bias-return'][0]
        name,_,j,stop=f.TUCKS[0]
        strip=p[name].grid
        assert all(r==g[i][j-1:j+2] for i,r in enumerate(strip))
        assert paths['A-skirt-crown'][-1]==strip[-1][0]
        mid=strip[stop//2]
        print(dx,dy,'bank span',round(dist(mid[0][:2],mid[-1][:2]),1),'tip, binding low point',
              *[(round(x),round(f.HEIGHT-y)) for x,y,_ in (strip[-1][1],min(hem[0],key=lambda p:p[1]))])
