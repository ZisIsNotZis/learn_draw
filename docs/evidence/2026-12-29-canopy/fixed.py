"""Fingerprint the supports even where the depth winner changes."""
from hashlib import sha256
from source.full import figure as f, assemble_full
layers={}
for tri,colour,key in assemble_full.scene_faces(f.build()):
    if not key.startswith('A-hair-'):
        layers.setdefault(key,sha256()).update(repr((tri,colour)).encode())
for key,digest in sorted(layers.items()):
    print(key,digest.hexdigest())
