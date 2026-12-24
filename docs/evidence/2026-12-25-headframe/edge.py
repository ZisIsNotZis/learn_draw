"""Follow the frontmost surface from the nose past the near cheek."""
from source.full import figure as f,assemble_full
from itertools import groupby
faces=assemble_full.scene_faces(f.build())
for row in (285,305,325,345,365,520):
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
        for x in range(max(650,int(l)),min(int(r)+1,1024)):
            if l<=x+.5<r:
                v=z+(x+.5-l)*(w-z)/(r-l)
                front[x]=max(front.get(x,(-1e9,'')),(v,name))
    for name,group in groupby(range(650,1024),lambda x:front.get(x,(0,''))[1]):
        xs=list(group)
        if name.startswith(('A-face','A-hair','A-right','A-near-ear')):
            print(row,xs[0],xs[-1],name)
