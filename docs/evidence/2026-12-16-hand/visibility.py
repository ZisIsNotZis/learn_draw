"""Retain every potential occluder of the hand and compare without the skirt."""
import sys
from pathlib import Path
from collections import Counter
from source.full import figure, assemble_full
from scripts.vector_visibility import visible_fragments, bbox, overlaps, depth_plane
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-hat"))
from crossings import intersect

scene = figure.build()
faces = assemble_full.scene_faces(scene)
digits = ("A-hand","A-thumb","A-finger-")
cloth = tuple(figure.lower_parts())
hand = bbox([p for tri,_,name in faces if name.startswith(digits) for p in tri])
near = [f for f in faces if overlaps(hand,bbox(f[0]))]
def areas(group):
    result = Counter()
    for ring,_,name in visible_fragments(group):
        if name.startswith(digits):
            result[name] += abs(sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(ring,ring[1:]+ring[:1])))/2
    return result
actual = areas(near)
clear = areas([f for f in near if f[2] not in cloth])
print("part / visible / without cloth")
for name in clear:
    print(name,round(actual[name]),round(clear[name]))
bounds = [(tri,name,bbox(tri),depth_plane(tri)) for tri,_,name in faces]
for tri,name,box,_ in bounds:
    if name.startswith(digits+("A-arm","A-far-arm")):
        for other,owner,rect,plane in bounds:
            if owner != name and plane and overlaps(box,rect):
                assert not intersect(tri,other,plane),(name,owner)
print("no transverse limb crossings")

# Test the actual depth-clipped ink at the outer wrist and knuckle.
from source.lines import Occluders, visible_runs_of_mark, densify
occluders = Occluders(faces)
runs = {}
for name,_,_,_,points in assemble_full.mark_geometry(scene):
    if name in ("A-arm-side-1","A-hand-side-1","A-finger-4-side-1"):
        samples = densify(points)
        runs[name] = [(samples[i], samples[j]) for i,j in visible_runs_of_mark(points,occluders) if j>i]
for name,segments in runs.items():
    print(name,[(tuple(round(x,2) for x in (a[0],1024-a[1])),
                 tuple(round(x,2) for x in (b[0],1024-b[1]))) for a,b in segments])
