"""Locate open background intervals through all foreground geometry by scanline."""
from source.full import figure,assemble_full

faces = assemble_full.scene_faces(figure.build())
def intervals(y):
    runs = []
    for tri,_,name in faces:
        xs = []
        for a,b in zip(tri,tri[1:]+tri[:1]):
            if min(a[1],b[1])<=y<max(a[1],b[1]):
                xs.append(a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1]))
        if xs and max(xs)>800:
            runs.append((min(xs),max(xs),name))
    end,prior = 800,None
    for lo,hi,name in sorted(runs):
        if hi<=end:
            continue
        if lo>end+1e-6 and prior and lo<figure.WIDTH:
            yield (round(end,1),round(lo,1),prior,name)
        end,prior=hi,name
for y in (450,480,520,560,600,640):
    print(y,list(intervals(figure.HEIGHT-y)))
