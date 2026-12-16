"""Compare authored and actually visible facial surfaces, excluding stroke width."""
from source.full import figure as f,assemble_full
from scripts.vector_visibility import visible_fragments,bbox,overlaps
from collections import defaultdict
scene=f.build()
faces=assemble_full.scene_faces(scene)
keys=("A-face","A-eye-","A-lash-","A-iris-","A-glint-","A-brow-","A-hair-lock-")
box=bbox([q for tri,_,name in faces if name.startswith(keys) for q in tri])
local=[t for t in faces if overlaps(box,bbox(t[0]))]
def report(fragments):
    areas=defaultdict(float)
    bounds=defaultdict(list)
    for ring,_,name in fragments:
        if not name.startswith(keys): continue
        area=abs(sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(ring,ring[1:]+ring[:1])))/2
        if area<1e-7: continue
        areas[name]+=area
        bounds[name].extend((x,1024-y) for x,y,*_ in ring)
    return areas,bounds
raw,_=report(local)
shown,pts=report(visible_fragments(local))
bare,_=report(visible_fragments([t for t in local if t[2]!="A-hair-bangs"]))
for key in sorted(raw):
    if pts[key]:
        x,y=zip(*pts[key])
        print(key,*(round(v,1) for v in (min(x),min(y),max(x),max(y),shown[key],bare[key]-shown[key])))
    else: print(key,"hidden")
print("bridge, nose, chin",f.facial_axis()[:3])
