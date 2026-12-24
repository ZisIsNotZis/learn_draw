"""Audit the cloth boundary and round pens under changes in hip support."""
from source.full import figure as f, assemble_full as a
from source.lines import Occluders,densify,visible_runs_of_mark
from itertools import product
from unittest.mock import patch
from math import dist

def point_gap(p,a,b):
    v=[b[i]-a[i] for i in (0,1)]
    t=max(0,min(1,sum((p[i]-a[i])*v[i] for i in (0,1))/sum(k*k for k in v)))
    return dist(p[:2],[a[i]+t*v[i] for i in (0,1)])

def segment_gap(a,b,c,d):
    def side(p,q,r):
        return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    if side(a,b,c)*side(a,b,d)<0 and side(c,d,a)*side(c,d,b)<0:
        return 0
    return min(point_gap(p,u,v) for p,u,v in ((a,c,d),(b,c,d),(c,a,b),(d,a,b)))


def measure(dx,dy):
    scene=f.build()
    occ=Occluders(a.scene_faces(scene))
    marks={name:(owner,kind,p) for name,owner,kind,_,p in a.mark_geometry(scene)}
    def lines(p):
        pts=densify(p)
        for i,j in visible_runs_of_mark(p,occ):
            yield pts[i:j+1]
    _,kind,p=marks['A-skirt-selvedge']
    runs=list(lines(p))
    radius=f.LINE_POLICY[kind][1]/2
    chains=[(a,b) for line in runs for a,b in zip(line,line[1:])]
    gaps={}
    for name,(owner,kind,p) in marks.items():
        if owner not in ('A-thumb','A-finger-4'): continue
        for line in lines(p):
            limit=radius+f.LINE_POLICY[kind][1]/2
            distance=min(segment_gap(u,v,a,b) for u,v in zip(line,line[1:])
                         for a,b in chains if min(a[1],b[1])-40<=max(u[1],v[1])
                         and min(u[1],v[1])-40<=max(a[1],b[1]))
            assert distance<40
            gaps[owner]=min(gaps.get(owner,50),distance-limit)
    print(dx,dy,len(runs),*(round(gaps[k],3) for k in ('A-thumb','A-finger-4')),flush=True)

far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT["seat_depth"]-dx):
        measure(dx,dy)
