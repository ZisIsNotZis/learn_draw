"""Distinguish geometric motion of the eye from clipping by a lock."""
from scripts.vector_visibility import visible_fragments
from source.full import figure as f,assemble_full

scene=f.build()
faces=assemble_full.scene_faces(scene)
def area(names):
    stack=[face for face in faces if face[2] in names]
    return sum(abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(ring,ring[1:]+ring[:1])))/2
               for ring,_,key in visible_fragments(stack) if key=="A-eye-left")

eye={"A-eye-left","A-upper-lid-left","A-lash-left"}
bare=area(eye)
for part in ("fall-left","fall-left-shade","curl-left","lock-left","back","bangs"):
    loss=bare-area(eye|{"A-hair-"+part})
    print(part,round(loss,4))
