"""Projected aperture and visible facial skin before ink and light."""
from scripts.vector_visibility import bbox, overlaps, visible_fragments
from source.full import figure as f, assemble_full

scene=f.build()
faces=assemble_full.scene_faces(scene)
def area(r):
    return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(r,r[1:]+r[:1])))/2

def exposed(name,exclude=()):
    own=[tri for tri,_,key in faces if key==name]
    bounds=bbox([p for tri in own for p in tri])
    # Exclude the internal colours when measuring the entire opening.
    stack=[t for t in faces if t[2] not in exclude and overlaps(bounds,bbox(t[0]))
           and max(p[2] for p in t[0])>=own[0][0][2]-1e-6]
    return sum(area(ring) for ring,_,key in visible_fragments(stack) if key==name)

skin=exposed("A-face")
print("visible facial skin",round(skin,2),flush=True)
hair={key for key in scene["parts"] if key.startswith("A-hair-")}
for side in ("left","right"):
    eye="A-eye-"+side
    internal={"A-"+part+"-"+side for part in ("iris","iris-deep","pupil","glint")}
    lids={"A-"+part+"-"+side for part in ("lash","upper-lid")}
    bare=area([(p.u,p.v) for p in scene["parts"][eye].outline])
    without=exposed(eye,internal|hair)
    shown=exposed(eye,internal)
    uncovered=exposed(eye,internal|lids|hair)
    assert abs(uncovered-bare)<1e-4
    print(side,"bare, after lids, after hair, relative to skin",
          *(round(a,3) for a in (bare,without,shown,shown/skin)),flush=True)
    for material in ("pupil","glint","lash","brow"):
        key="A-"+material+"-"+side
        whole=area([(p.u,p.v) for p in scene["parts"][key].outline])
        seen=exposed(key)
        assert 0<=seen<=whole+1e-4
        print(side,material,round(whole,2),round(seen,2))
