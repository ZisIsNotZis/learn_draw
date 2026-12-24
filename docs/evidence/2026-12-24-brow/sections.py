"""Sample the foremost surface across the brow shelf before applying ink."""
from itertools import groupby
from source.full import figure as f, assemble_full
from scripts.vector_visibility import depth_plane

def section(faces,y):
    hits = {x:[] for x in range(610,771)}
    height = f.HEIGHT-y
    for tri,_,key in faces:
        xs,ys,_ = zip(*tri)
        if not min(ys)<=height<=max(ys) or max(xs)<610 or min(xs)>770:
            continue
        plane = depth_plane(tri)
        if not plane:
            continue
        a,b,c = plane
        for x,stack in hits.items():
            if not min(xs)<=x<=max(xs):
                continue
            def side(p,q):
                return (q[0]-p[0])*(height-p[1])-(q[1]-p[1])*(x-p[0])
            signs = [side(p,q) for p,q in zip(tri,tri[1:]+tri[:1])]
            if not min(signs)<0<max(signs):
                stack.append((a*x+b*height+c,key))
    def owner(x):
        return max(hits[x],default=(0,"field"))[1]
    return [(k,g[0],g[-1]) for k,it in groupby(hits,owner) if (g:=list(it))]
faces = assemble_full.scene_faces(f.build())
for y in range(200,261,5):
    print(y,*(f'{a}-{b} {name[2:]}' for name,a,b in section(faces,y)
              if not name.startswith('A-hair-')))
