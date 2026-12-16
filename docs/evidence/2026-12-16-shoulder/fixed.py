"""Hash components in world coordinates before visibility is computed."""
import hashlib
from source.full import figure,assemble_full

scene = figure.build()
names = ("A-arm","A-far-arm","A-hand","A-finger","A-thumb","A-bow","A-collar",
         "A-left-sleeve","A-right-sleeve","A-left-cuff","A-right-cuff","A-waist-band","A-skirt")
faces = [face for face in assemble_full.scene_faces(scene) if face[2].startswith(names)]
lines = [mark for mark in assemble_full.mark_geometry(scene) if mark[1].startswith(names)]
print(len(faces),len(lines),hashlib.sha256(repr((faces,lines)).encode()).hexdigest())
