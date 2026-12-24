"""Check whether a missing fold report concerns ink or the layers in front of it."""
from math import dist
from source.full import figure, assemble_full
from source.lines import Occluders,visible_runs,densify

scene=figure.build()
faces=assemble_full.scene_faces(scene)
panels={"A-blouse-fall-far","A-blouse-fall-near"}
bow={"A-bow-ribbon"}
def length(line):
    return round(sum(dist(a[:2],b[:2]) for a,b in zip(line,line[1:])),1)
for name,owner,_,_,points in assemble_full.mark_geometry(scene):
    if not name.startswith(("A-blouse-tuck","A-blouse-pinch")):
        continue
    def visible(drop):
        layers=Occluders([t for t in faces if t[2] not in drop])
        samples=densify(points)
        return round(sum(length(samples[i:j+1]) for i,j in visible_runs(samples,layers)),1)
    print(name,length(points),*(visible(drop) for drop in (set(),bow,panels,bow|panels)))
