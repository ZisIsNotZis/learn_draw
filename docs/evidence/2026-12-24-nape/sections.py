"""Separate available neck support from its exposure at image-space probes."""
from itertools import groupby
import sys
from source.full import figure as f, assemble_full
from scripts.vector_visibility import depth_plane

if "--reference" in sys.argv:
    from PIL import Image
    ref = Image.open("image.jpg")
    def pink(x,y):
        r,g,b = ref.getpixel((x,y))
        return r > g+16 and b > g and r > b and g > 125
else:
    ref = None

scene = f.build()
faces = assemble_full.scene_faces(scene)
for y in range(355,421,7):
    hits = {x:[] for x in range(680,801)}
    height = f.HEIGHT-y
    for tri,_,key in faces:
        xs,ys,_ = zip(*tri)
        if not min(ys)<=height<=max(ys) or max(xs)<680 or min(xs)>800:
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
    support = [x for x,s in hits.items() if any(k=="A-neck" for _,k in s)]
    def runs(points,identify):
        return [(k,row[0],row[-1]) for k,g in groupby(points,identify)
                if (row:=list(g)) and k]
    print(y, runs(hits,lambda x:pink(x,y)) if ref else "",
          len(support),runs(support,owner))
