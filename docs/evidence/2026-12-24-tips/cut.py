"""Check that each free edge is recessed and remains on the blue reverse."""
from source.full import figure as f,ribbon as r
from source.parts.frames import face_normal_z
from math import dist
from unittest.mock import patch

for scale in (.85,1.,1.15):
    with patch.object(f,"TORSO_SCALE",scale):
        parts=f.build()["parts"]
        silk=parts[r.OWNER]
        n=r.STEPS//3
        stride=2*(len(silk.grid[0])-1)
        for tip,step in ((0,1),(-1,-1)):
            row=silk.grid[tip]
            a,m,b=row[0],row[r.HALF_COLS],row[-1]
            inner=silk.grid[tip+step*n][r.HALF_COLS]
            mid=tuple((x+y)/2 for x,y in zip(a,b))
            width=dist(a,b)
            assert abs(dist(mid,m)/width-.32)<1e-10
            assert dist(m,inner)<dist(mid,inner)
            faces=silk.faces()
            end=faces[:n*stride] if step>0 else faces[-n*stride:]
            print(scale,tip,round(width,2),round(dist(mid,m),2),
                  sum(face_normal_z(*tri)>=0 for tri,_,_ in end))
            assert all(face_normal_z(*tri)<0 for tri,_,_ in end)
