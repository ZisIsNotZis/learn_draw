"""Horizontal z sections before ink. Each section is a set of linear depth functions."""
from source.full import figure as f, assemble_full as a
import itertools
from collections import defaultdict

def intervals(faces, row):
    y=f.HEIGHT-row-.5
    for tri,_,name in faces:
        cuts=[]
        for (x,b,z),(u,c,w) in zip(tri,(*tri[1:],tri[0])):
            if min(b,c)<=y<max(b,c):
                t=(y-b)/(c-b)
                cuts.append((x+t*(u-x),z+t*(w-z)))
        if not cuts: continue
        (x,z),(u,w)=sorted(cuts)
        if u-x<1e-8 or x>710 or u<510: continue
        slope=(w-z)/(u-x)
        yield x,u,slope,z-x*slope,name

def visible(lines):
    cuts={v for line in lines for v in line[:2]}
    for (x,u,m,b,_),(p,q,n,c,_) in itertools.combinations(lines,2):
        if m!=n:
            t=(c-b)/(m-n)
            if max(x,p)<t<min(u,q): cuts.add(t)
    cuts=sorted(cuts)
    for l,r in zip(cuts,cuts[1:]):
        t=(l+r)/2
        _,name=max(((m*t+b,k) for x,u,m,b,k in lines if x<=t<=u),default=(0,None))
        if name: yield name,l,r

faces=[(tri,c,k) for tri,c,k in a.scene_faces(f.build())
       if min(v[0] for v in tri)<710 and max(v[0] for v in tri)>510
       and max(v[1] for v in tri)>f.HEIGHT-740 and min(v[1] for v in tri)<f.HEIGHT-430]
for y in range(430,740):
    widths=defaultdict(float)
    for k,x,u in visible(list(intervals(faces,y))):
        widths[k]+=u-x
    print(y,*[round(widths['A-'+name],1) for name in ('left-sleeve','left-cuff','far-arm','bow-ribbon')])
