"""First loss of projected orientation along a proposed vertical gather."""
from source.full import figure as f
from source.parts.frames import face_normal_z
from itertools import product
from unittest.mock import patch
far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        after=f.gathered_apron()
        with patch.object(f,'rising_edge',lambda *args:0.):
            before=f.gathered_apron()
        bounds=[]
        for key in before:
            for (a,_,_),(b,_,_) in zip(before[key].faces(),after[key].faces(),strict=True):
                assert all(p[0]==q[0] and p[2]==q[2] for p,q in zip(a,b))
                if a==b: continue
                start,end=face_normal_z(*a),face_normal_z(*b)
                assert start>0
                if end<start:
                    bounds.append((start/(start-end),key,round(sum(p[0] for p in a)/3,1),
                                   round(f.HEIGHT-sum(p[1] for p in a)/3,1)))
        print(dx,dy,*min(bounds))
