"""Check shoulder tangents and the distribution of visible material on each tail."""
from collections import Counter
from math import dist
from unittest.mock import patch
from source.full import figure as f, ribbon as r, assemble_full
from source.parts.frames import face_normal_z
from scripts.vector_visibility import visible_fragments, bbox, overlaps


def derivative(points):
    # Exact one-sided difference for a uniformly sampled cubic, per sample.
    return tuple(sum(k*getattr(p,coord) for k,p in zip((-11,18,-9,2),points))/6
                 for coord in ("u","v"))


for scale in (.85,1.,1.15):
    with patch.object(f,"TORSO_SCALE",scale):
        parts=f.build()["parts"]
        for side in ("left","right"):
            leaf=parts["A-collar-"+side]
            a,b=(edge.points for edge in leaf.edges)
            assert a[-1]==b[0] and a+b[1:]==leaf.outline
            out=derivative(b)
            assert abs(out[0])<1e-8 and out[1]<0
            assert dist(tuple(-q for q in derivative(a[::-1])),out)<1e-8
            assert dist(leaf.frame.support().local_to_world(b[-1]),
                        parts[r.OWNER].anchors["pin"][0])<1e-8

scene=f.build()
tie=scene["parts"][r.OWNER]
names=[name for name,_ in r.sections()]
stride=2*r.STEPS*(len(tie.grid[0])-1)
faces=[]
for i,(tri,dye,_) in enumerate(tie.faces()):
    section=i//stride
    panel=("long" if section<names.index("root") else
           "short" if section>=names.index("knot") else "centre")
    front=face_normal_z(*tri)>=0
    expected=tie.front_fill if front else tie.back_fill
    if type(tie).__name__=="FacedRibbon" and panel!="centre" and not front:
        expected="#516b9c"
    assert dye==expected
    faces.append((tri,dye,panel+("+" if front else "-")))
bounds=bbox([p for row in tie.grid for p in row])
others=[face for face in assemble_full.scene_faces(scene)
        if face[2]!=tie.name and overlaps(bounds,bbox(face[0]))]
totals=Counter()
for ring,color,panel in visible_fragments(faces+others):
    if panel.startswith(("long","short","centre")):
        totals[panel]+=abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(ring,ring[1:]+ring[:1])))/2
print({k:round(v,1) for k,v in sorted(totals.items())})

# Compare the same construction intervals across isolated builds.
from hashlib import sha256
for label,rows in (("whole",tie.grid),
                   ("tied",tie.grid[names.index("root")*r.STEPS:names.index("knot")*r.STEPS+1]),
                   ("spine",tuple(row[r.HALF_COLS] for row in tie.grid))):
    print(label,sha256(repr(rows).encode()).hexdigest())
