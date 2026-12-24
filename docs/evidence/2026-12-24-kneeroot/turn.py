"""Follow the far facing, its reverse and the ridge as the other knee moves."""
from unittest.mock import patch
from source.full import figure as f
from source.parts.frames import face_normal_z
from math import dist
far,knee,hip=f.LAYOUT['lap_supports']
last=None
for dx in range(-12,13):
    with patch.dict(f.LAYOUT,lap_supports=(far,(knee[0]+dx,knee[1]),hip)):
        p=f.lower_parts()
        n=len(p['A-fold-cream'].grid)-1
        rows=len(p['A-far-reverse'].grid)-1
        row=n-rows
        rim=p['A-fold-cream'].grid[row][-1]
        assert all(face_normal_z(*tri)>0 for name in ('A-fold-cream','A-far-reverse')
                   for tri,_,_ in p[name].faces())
        start=next(pts[0] for name,_,_,pts,_ in f.lap_marks(p) if name=='A-skirt-ridge')
        if hasattr(f,'seat_turn'):
            u=f.seat_turn(2*row/n)
            assert abs((u-1)*(f.HEIGHT+90-far[1])-f.FAR_DROP*(knee[0]+dx-far[0]))<1e-8
            assert row==f.far_row() and abs(f.far_turn(u)-.05)<1e-6
            assert start in p['A-skirt-teal'].grid[row]
        step=0 if last is None else dist(last[:2],start[:2])
        print(dx,row,round(rim[0],2),round(f.HEIGHT-rim[1],2),round(step,3))
        last=start
