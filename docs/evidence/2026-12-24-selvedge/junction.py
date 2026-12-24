"""Audit the cloth boundary and round pens under changes in hip support."""
from source.full import figure as f, assemble_full as a
from source.lines import Occluders,densify,visible_runs_of_mark
from itertools import product
from unittest.mock import patch
from math import dist
import numpy as np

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

def xy(p):
    return round(p[0],1),round(f.HEIGHT-p[1],1)

def measure(dx,dy):
    s=f.build()
    occ=Occluders(a.scene_faces(s))
    marks={n:(k,cls,p) for n,k,cls,_,p in a.mark_geometry(s)}
    def runs(p):
        pts=densify(p)
        return [pts[i:j+1] for i,j in visible_runs_of_mark(p,occ)]
    k,cls,p=marks["A-skirt-selvedge"]
    assert tuple(r[-1] for r in s["parts"][k].grid)==p
    edge=runs(p)
    radius=f.LINE_POLICY[cls][1]/2
    print("hip",dx,dy,"edge",[(xy(r[0]),xy(r[-1])) for r in edge])
    assert len(edge)==3
    if "A-skirt-valley-grip" in marks:
        owner,kind,line=marks["A-skirt-valley-grip"]
        assert owner==k
        assert abs(line[0][1]-s["parts"]["A-finger-1"].grid[0][0][1])<1e-8
        assert min(point_gap(line[0],u,v) for u,v in zip(p,p[1:]))<1e-8
        # Both endpoints of each segment must lie in the same triangle.
        triangles=np.array([tri for tri,_,_ in s["parts"][k].faces()])
        base=triangles[:,0]
        axes=triangles[:,1:]-base[:,None,:]
        inverse=np.linalg.pinv(axes)
        def inside(pt):
            uv=np.einsum("ni,nij->nj",pt-base,inverse)
            delta=np.einsum("ni,nij->nj",uv,axes)+base-pt
            return ((np.min(uv,axis=1)>=-1e-8)&(uv.sum(axis=1)<=1+1e-8)
                    &(np.linalg.norm(delta,axis=1)<1e-8))
        for u,v in zip(line,line[1:]):
            assert (inside(u)&inside(v)).any()
        visible=runs(line)
        print("pull",xy(line[0]),xy(line[-1]),[(xy(r[0]),xy(r[-1])) for r in visible])
        assert len(visible)==1
    contacts=set()
    for name,(owner,kind,path) in marks.items():
        if not owner.startswith(("A-finger-","A-thumb","A-hand")):
            continue
        for line in runs(path):
            def clearance(pt):
                return min(point_gap(pt,u,v) for r in edge for u,v in zip(r,r[1:]))-radius-f.LINE_POLICY[kind][1]/2
            gaps=[clearance(point) for point in line]
            if owner in ("A-finger-1","A-finger-2","A-finger-3"):
                assert gaps[0]>0 and gaps[-1]<0
                contacts.add(name)
            if owner in ("A-thumb","A-finger-4"):
                # Compare complete stroke segments, including the round caps.
                limit=radius+f.LINE_POLICY[kind][1]/2
                exact=min(segment_gap(a,b,u,v) for a,b in zip(line,line[1:])
                          for r in edge for u,v in zip(r,r[1:]) if
                          min(a[1],b[1])-40<=max(u[1],v[1]) and
                          max(a[1],b[1])+40>=min(u[1],v[1]))
                print("clearance",name,exact-limit)
                assert limit<exact<40
            print(name,xy(line[0]),xy(line[-1]),"start,end,min",*(round(x,2) for x in (gaps[0],gaps[-1],min(gaps))),"touches",sum(x<=0 for x in gaps),len(line))

    assert len(contacts)==6

far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT["seat_depth"]-dx):
        measure(dx,dy)
