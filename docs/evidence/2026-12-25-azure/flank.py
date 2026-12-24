"""Track signed separation of cloth and forearm below the belt, before ink."""
from source.full import figure as f
from unittest.mock import patch
from itertools import product,groupby
import math
far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        parts=f.build()['parts']
        def bank(names):
            result={}
            for key in names:
                for tri,_,_ in parts['A-'+key].faces():
                    for (a,b,_),(c,d,_) in zip(tri,tri[1:]+tri[:1]):
                        b,d=f.HEIGHT-b,f.HEIGHT-d
                        for row in range(max(720,math.ceil(min(b,d)-.5)),min(850,math.ceil(max(b,d)-.5))):
                            result.setdefault(row,[]).append((a+(c-a)*(row+.5-b)/(d-b),key))
            return result
        arm=bank(['arm'])
        cloth=bank(['skirt-front','underskirt','skirt-teal','fold-mint','fold-shadow'])
        rows=[]
        for j in sorted(arm.keys() & cloth.keys()):
            left,owner=max(cloth[j])
            right=min(arm[j])[0]
            rows.append((j,right-left,owner))
        print(dx,dy,
              [(sign,len(list(run))) for sign,run in groupby(rows,lambda row:row[1]>0)])
        if dx==dy==0: print([(j,round(w,1),k) for j,w,k in rows if j%10==0])
