"""Resolve entire scene over the cheek, cap and cuff at half-unit samples."""
from source.full import figure as f, assemble_full
from itertools import groupby

faces=assemble_full.scene_faces(f.build())
for y in (350,390,420,430,445,470,495,520,560,590,620):
    top={x:(-1.,'sky') for x in range(760,960)}
    for tri,_,key in faces:
        points=[]
        for a,b in zip(tri,tri[1:]+tri[:1]):
            if min(a[1],b[1])<=f.HEIGHT-y-.5<max(a[1],b[1]):
                t=(f.HEIGHT-y-.5-a[1])/(b[1]-a[1])
                points.append(tuple(a[k]+t*(b[k]-a[k]) for k in (0,2)))
        if not points: continue
        (l,z),(r,w)=sorted(points)
        for x in range(max(int(l),760),min(int(r)+1,960)):
            if l<=x+.5<r:
                top[x]=max(top[x],(z+(x+.5-l)*(w-z)/(r-l),key.removeprefix('A-')))
    print(y,[(v[0],v[-1],key) for key,xs in groupby(top,key=lambda x:top[x][1])
             if len(v:=list(xs))>=2])
