"""Trace visible cloth to its material interval, retaining all depth competitors."""
from collections import Counter
from source.full import assemble_full, figure, ribbon
from scripts.vector_visibility import bbox, overlaps, visible_fragments

scene = figure.build()
tie = scene["parts"][ribbon.OWNER]
stations = list(scene["meta"]["bow"])
step = 2*(len(tie.grid[0])-1)*ribbon.STEPS
labels = {tri:stations[i//step] for i,(tri,_,_) in enumerate(tie.faces())}
bounds = bbox([p for row in tie.grid for p in row])
faces = [(tri,tone,labels[tri] if owner==tie.name else None)
         for tri,tone,owner in assemble_full.scene_faces(scene) if overlaps(bounds,bbox(tri))]
areas = Counter()
for ring,tone,name in visible_fragments(faces):
    if name:
        areas[name,tone]+=abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(ring,ring[1:]+ring[:1])))/2
print("interval starting at / front / back")
for name in stations[:-1]:
    print(name,round(areas[name,tie.front_fill],2),round(areas[name,tie.back_fill],2))
