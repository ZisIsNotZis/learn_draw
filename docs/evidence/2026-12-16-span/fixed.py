"""Compare pre-occlusion surfaces and marks by owner across the two experiments."""
from hashlib import sha256
from source.full import figure, assemble_full

scene = figure.build()
faces = assemble_full.scene_faces(scene)
marks = assemble_full.mark_geometry(scene)
for tag,skip in (('except sleeve',{'A-right-sleeve'}),('except lap',set(figure.lower_parts()))):
    kept = [face for face in faces if face[2] not in skip]
    lines = [mark for mark in marks if mark[1] not in skip]
    print(tag,len(kept),len(lines),sha256(repr((kept,lines,scene['washes'],scene['lights'])).encode()).hexdigest())
