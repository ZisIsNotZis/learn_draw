"""Check which neck and collar surfaces actually reach the viewer."""
from source.full import figure, assemble_full
from scripts.vector_visibility import visible_fragments, overlaps, bbox
from collections import defaultdict

faces = assemble_full.scene_faces(figure.build())
keys = ("A-neck","A-visible-neck-skin","A-collar-")
window = bbox([p for tri,_,name in faces if name.startswith(keys) for p in tri])
region = [f for f in faces if overlaps(bbox(f[0]),window)]
areas = defaultdict(float)
vertices = defaultdict(list)
for ring,_,name in visible_fragments(region):
    if name.startswith(keys):
        area = abs(sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(ring,ring[1:]+ring[:1])))/2
        if area>1e-6:
            areas[name]+=area
            vertices[name].extend((x,1024-y) for x,y,*_ in ring)
for name in sorted(areas):
    print(name,round(areas[name]),[(round(min(v)),round(max(v))) for v in zip(*vertices[name])])
