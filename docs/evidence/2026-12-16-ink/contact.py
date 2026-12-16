"""Check transverse crossings involving the new neck against the full default scene."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-hat"))
from crossings import bbox,overlaps,intersect,depth_plane
from source.full import figure,assemble_full

world=assemble_full.scene_faces(figure.build())
others=[(t,name,bbox(t),depth_plane(t)) for t,_,name in world if name!="A-neck"]
for t,_,name in world:
    if name!="A-neck":
        continue
    bounds=bbox(t)
    for q,owner,box,plane in others:
        if plane and overlaps(bounds,box):
            assert not intersect(t,q,plane),owner
print("no transverse neck crossing")
