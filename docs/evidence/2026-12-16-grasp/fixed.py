"""Verify the non-reaching parts, the cuff and the unchanged projection to the wrist."""
from source.full import figure as f, assemble_full as renderer
from hashlib import sha256
scene=f.build()
faces=renderer.scene_faces(scene)
moving=("A-arm","A-hand","A-thumb","A-finger-")
fixed=[face for face in faces if not face[2].startswith(moving)]
arm=[[q[:2] for q in row] for row in scene["parts"]["A-arm"].grid]
marks=[line for line in renderer.mark_geometry(scene) if not line[1].startswith(moving)]
for group in (fixed,arm,marks,scene["lights"],scene["washes"]):
    print(len(group),sha256(repr(group).encode()).hexdigest())
