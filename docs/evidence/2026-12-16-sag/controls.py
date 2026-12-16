"""Compare nominal triangles and ink before visibility, retaining all depth values."""
from source.full import figure as f, assemble_full
from hashlib import sha256

scene = f.build()
for key,omit in [('outside skirt',set(f.lower_parts())),('outside binding',{'A-underskirt'})]:
    faces = [t for t in assemble_full.scene_faces(scene) if t[2] not in omit]
    marks = [m for m in assemble_full.mark_geometry(scene) if m[1] not in omit]
    fields = [scene[k] for k in ('lights','washes','field','pressure')]
    print(key,len(faces),len(marks),sha256(repr((faces,marks,fields)).encode()).hexdigest())
