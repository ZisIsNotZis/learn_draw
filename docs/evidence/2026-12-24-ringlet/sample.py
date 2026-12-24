"""Identify the closest triangle at the reference colour probes."""
from source.full import figure as f,assemble_full
from scripts.vector_visibility import depth_plane

faces=assemble_full.scene_faces(f.build())
def owner(x,y):
    hits=[]
    for tri,_,key in faces:
        def side(a,b):
            return (b[0]-a[0])*(f.HEIGHT-y-a[1])-(b[1]-a[1])*(x-a[0])
        signs=[side(a,b) for a,b in zip(tri,tri[1:]+tri[:1])]
        if min(signs)<0<max(signs):
            continue
        plane=depth_plane(tri)
        if plane:
            a,b,c=plane
            hits.append((a*x+b*(f.HEIGHT-y)+c,key))
    return max(hits,default=(0,"field"))[1]

for x,y in ((769,332),(768,337),(766,341),(738,375),(750,387),(728,397),
            (743,232),(750,240),(702,322),(742,309)):
    print(x,y,owner(x,y))
