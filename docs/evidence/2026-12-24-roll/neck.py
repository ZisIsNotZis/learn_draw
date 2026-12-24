"""Identify which collar leaf covers the changed part of the neck."""
from source.full import figure,assemble_full
from scripts.vector_visibility import visible_fragments,bbox,overlaps
scene=figure.build()
part=scene["parts"]["A-neck"]
bounds=bbox([part.frame.support().local_to_world(p) for p in part.outline])
faces=[t for t in assemble_full.scene_faces(scene) if overlaps(bounds,bbox(t[0]))]
for omit in ((),("A-collar-left",),("A-collar-right",),("A-collar-left","A-collar-right")):
    items=[t for t in faces if t[2] not in omit]
    area=sum(abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(ring,ring[1:]+ring[:1])))/2
             for ring,_,name in visible_fragments(items) if name=="A-neck")
    print(omit,round(area,4))
