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

from itertools import groupby
faces=a.scene_faces(f.build())
for y in (590,610,630,650,670,700,720):
    spans=visible(list(intervals(faces,y)))
    print(y,end=' ')
    for name,group in groupby(spans,lambda r:r[0]):
        rows=list(group)
        l,r=rows[0][1],rows[-1][2]
        if l<645 and r>565:print(name[2:],round(l),round(r),end=' ')
    print()
