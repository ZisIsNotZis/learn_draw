"""Fingerprint all triangles without dye, every stroke and every light."""
from hashlib import sha256
from source.full import figure as f,assemble_full as assembly

scene=f.build()
geometry=[(tri,name) for tri,dye,name in assembly.scene_faces(scene)]
marks=list(assembly.mark_geometry(scene))
for data in (geometry,marks,scene["lights"],scene["pressure"]):
    print(sha256(repr(data).encode()).hexdigest())
