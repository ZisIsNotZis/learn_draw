"""Certify a continuous, non-overlapping projection across the joined facing."""
from itertools import combinations,groupby
from pathlib import Path
from unittest.mock import patch
import sys
from source.parts.frames import face_normal_z
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import edges,crosses

def touches(point,edge):
    a,b=edge
    dx,dy=b.u-a.u,b.v-a.v
    px,py=point.u-a.u,point.v-a.v
    return abs(dx*py-dy*px)<1e-8 and 0<=dx*px+dy*py<=dx*dx+dy*dy


original=f.LAYOUT["lap_supports"]
for i in range(3):
    for change in (-8,0,8):
        contacts=list(original)
        x,y=contacts[i]
        contacts[i]=(x,y+change)
        with patch.dict(f.LAYOUT,lap_supports=contacts):
            parts=f.lower_parts()
            front,lining=(parts[k] for k in ("A-skirt-front","A-underskirt"))
            hem=front.grid[-1]
            assert hem==lining.grid[0]==f.lap_marks(parts)[0][3]
            # Positive projected orientation everywhere plus an injective
            # perimeter rules out overlaid patches within this disk.
            for panel in (front,lining):
                assert all(face_normal_z(*tri)>0 for tri,_,_ in panel.faces())
            rows=front.grid+lining.grid[1:]
            rim=list(rows[0])+[r[-1] for r in rows[1:]]+list(rows[-1][-2::-1])+[r[0] for r in rows[-2:0:-1]]
            outline=[f.Point(x,y) for x,y,z in rim]
            assert len(set(outline))==len(outline)
            assert not any(crosses(a,b) for a,b in combinations(edges(outline),2))
            assert not any(touches(q,e) for e in edges(outline) for q in outline if q not in e)
            runs=[]
            for descending,group in groupby(zip(hem,hem[1:]),lambda edge:edge[1][0]<edge[0][0]):
                if descending:
                    points=list(group)
                    runs.append(round(points[0][0][0]-points[-1][1][0],2))
            print(i,change,len(hem),runs)
            assert len(runs)==2
