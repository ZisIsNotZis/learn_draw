"""Locate the apparent extra limb among opaque surfaces, before ink and light."""
from source.full import figure as f,assemble_full
from itertools import groupby
faces=assemble_full.scene_faces(f.build())
for row in (620,675,750,825,850,875,900,975,1023):
    y=f.HEIGHT-row-.5
    front={}
    for tri,_,name in faces:
        points=[]
        for a,b in zip(tri,tri[1:]+tri[:1]):
            if min(a[1],b[1])<=y<max(a[1],b[1]):
                t=(y-a[1])/(b[1]-a[1])
                points.append(tuple(a[k]+t*(b[k]-a[k]) for k in (0,2)))
        if not points: continue
        (l,z),(r,w)=sorted(points)
        for x in range(max(0,int(l)),min(int(r)+1,1024)):
            if l<=x+.5<r:
                v=z+(x+.5-l)*(w-z)/(r-l)
                front[x]=max(front.get(x,(-1e9,'')),(v,name))
    for name,group in groupby(range(0,1024),lambda x:front.get(x,(0,''))[1]):
        xs=list(group)
        if name and xs[-1]>=760:
            print(row,xs[0],xs[-1],name)
