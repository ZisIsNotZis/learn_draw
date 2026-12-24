"""Check the cheek curl's turning radius before trying normal offsets."""
from itertools import product
from math import dist
from unittest.mock import patch
from source.full import figure as f

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        grid=f.build()['parts']['A-hair-lock-right'].grid
        mid=[((a[0]+b[0])/2,(a[1]+b[1])/2) for a,b in grid]
        unsafe=[]
        extrema=[]
        ratios=[]
        for i,(a,b,c) in enumerate(zip(mid,mid[1:],mid[2:]),1):
            width=dist(*grid[i])
            tangent=dist(a,c)
            fraction=abs(c[1]-a[1])/tangent
            twice_area=abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))
            radius=dist(a,b)*dist(b,c)*tangent/(2*twice_area) if twice_area else float('inf')
            if i>len(mid)*.41:
                ratios.append(fraction)
                if radius<=width/2:
                    unsafe.append(i)
                if (b[0]-a[0])*(c[0]-b[0])<0:
                    extrema.append((i,round(b[0]),round(f.HEIGHT-b[1]),round(radius,2),round(width/2,2)))
        print(yaw,roll,round(min(ratios),3),unsafe,extrema)
        # Counterfactual: turn every cross section normal to its tangent
        # without changing the centre or width. Check both triangles per cell.
        def orient(a,b,c):
            return (b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        sign=orient(grid[0][0],grid[1][0],grid[1][1])
        def flips(rows):
            return [i for i,((a,b),(c,d)) in enumerate(zip(rows,rows[1:]))
                    if min(sign*orient(a,c,d),sign*orient(a,d,b))<=0]
        assert not flips(grid)
        normal=[]
        for i,(x,y) in enumerate(mid):
            a,c=mid[max(i-1,0)],mid[min(i+1,len(mid)-1)]
            scale=dist(*grid[i])/(2*dist(a,c))
            normal.append([(x+(a[1]-c[1])*scale*k,y+(c[0]-a[0])*scale*k) for k in (1,-1)])
        print("folded intervals",flips(normal))
