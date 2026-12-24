"""Sample surface transitions below the lap along fixed image columns, before washes."""
from itertools import groupby
from source.full import figure as f,assemble_full
from scripts.vector_visibility import depth_plane
scene=f.build()
faces=assemble_full.scene_faces(scene)
for x in (60,130,200,280,360,450,525,610,680,750,805):
    hits={y:[] for y in range(730,1024)}
    for t,_,key in faces:
        xs,ys,_=zip(*t)
        if not min(xs)<=x<=max(xs) or min(ys)>294:
            continue
        plane=depth_plane(t)
        if plane is None:
            continue
        for y in range(max(730,int(1024-max(ys))),min(1024,int(1024-min(ys))+1)):
            v=1024-y
            signs=[(b[0]-a[0])*(v-a[1])-(b[1]-a[1])*(x-a[0]) for a,b in zip(t,t[1:]+t[:1])]
            if not min(signs)<0<max(signs):
                hits[y].append((plane[0]*x+plane[1]*v+plane[2],key))
    print(x,*[f'{ys[0]}-{ys[-1]} {n[2:]}' for n,g in groupby(hits,lambda y:max(hits[y],default=(0,'A-air'))[1]) if (ys:=list(g))])
