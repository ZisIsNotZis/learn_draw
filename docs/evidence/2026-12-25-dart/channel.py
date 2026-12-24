"""How much of the navy band remains between the two hanging fronts?"""
from unittest.mock import patch
from math import dist
from source.full import figure as f,assemble_full as a
from source.lines import Occluders,visible_runs_of_mark,densify
from source.parts.frames import face_normal_z

def at(line,y):
    for p,q in zip(line,line[1:]):
        if min(p[1],q[1])<=y<max(p[1],q[1]):
            return p[0]+(q[0]-p[0])*(y-p[1])/(q[1]-p[1])

for turn in range(26,37):
    with patch.dict(f.LAYOUT,turn=turn):
        scene=f.build()
        parts=scene["parts"]
        marks={k:points for k,_,_,_,points in a.mark_geometry(scene)}
        occ=Occluders(a.scene_faces(scene))
        center=marks["A-blouse-placket"]
        half=f.LINE_POLICY["hem"][1]/2
        sides=[]
        for side,col in (("far",-1),("near",0)):
            key="A-blouse-fall-"+side
            panel=parts[key]
            assert all(face_normal_z(*tri)>0 for tri,_,_ in panel.faces())
            sides.append([r[col] for r in panel.grid])
            if key+"-gather" in marks:
                line=marks[key+"-gather"]
                rail=panel.grid[4]
                assert all(any(abs(dist(p,x)+dist(x,q)-dist(p,q))<1e-8
                               for p,q in zip(rail,rail[1:])) for x in line)
                assert visible_runs_of_mark(line,occ)==((0,len(densify(line))-1),)
            hem=panel.grid[-1]
            assert len(visible_runs_of_mark(hem,occ))==1
        widths=[]
        for i in range(f.HEIGHT*4):
            y=f.HEIGHT-i/4
            left,mid,right=(at(line,y) for line in (sides[0],center,sides[1]))
            if None in (left,mid,right):
                continue
            assert left<right
            widths.append((min(mid+half,right)-max(mid-half,left),i/4,mid-left,right-mid))
        print(turn,*[round(v,2) for v in min(widths)],len(visible_runs_of_mark(center,occ)))
