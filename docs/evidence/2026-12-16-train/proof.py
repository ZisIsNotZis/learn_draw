"""Check the recesses, attachment of ink, and isolation of the colour pass."""
from source.full import figure as f,assemble_full
from source.lines import Occluders,visible_runs_of_mark,densify
from hashlib import sha256
import math
from unittest.mock import patch

scene=f.build()
faces=assemble_full.scene_faces(scene)
occluders=Occluders(faces)
for name,group in (
    ("geometry",[(tri,owner) for tri,_,owner in faces]),
    ("non-train surfaces",[q for q in faces if q[2]!="A-skirt-teal"]),
    ("marks",scene["sheet_marks"])):
    print(name,sha256(repr(group).encode()).hexdigest())
for name,owner,_,_,points in assemble_full.mark_geometry(scene):
    if not name.startswith("A-skirt-"): continue
    samples=densify(points)
    runs=visible_runs_of_mark(points,occluders)
    def xy(i):
        x,y,_=samples[i]
        return round(x),round(f.HEIGHT-y)
    print(name,[(xy(a),xy(b)) for a,b in runs])
    if "valley" in name:
        assert runs and any(xy(a)[1]<f.HEIGHT for a,b in runs)
if not hasattr(f,"TRAIN_VALLEYS"):
    raise SystemExit
base=f.LAYOUT["lap_supports"]
for i in range(3):
    for dy in (-8,0,8):
        supports=list(base)
        x,y=supports[i]
        supports[i]=(x,y+dy)
        with patch.dict(f.LAYOUT,lap_supports=supports):
            cloth=f.lower_parts()
            train=cloth["A-skirt-teal"].grid
            marks=[m for m in f.lap_marks(cloth) if "valley" in m[0]]
            assert len(marks)==2
            bend=len(train)//2
            for j,mark in zip(f.TRAIN_VALLEYS,marks):
                assert mark[3]==tuple(r[j] for r in train[bend:])
                assert train[bend][j]==f.lap_point(1,j/f.TRAIN_COLS)
                for k,row in enumerate(train[bend+1:],1):
                    t=k/bend
                    s=j/f.TRAIN_COLS
                    v=s-.19*math.sin(math.pi*s)*t
                    plain=f.lap_point(1+t,v)
                    assert math.isclose(plain[2]-row[j][2],.052*t,abs_tol=1e-10)
                    # The first row still slopes over the knee. Test concavity
                    # against the transverse chord, then full valley relief.
                    left,mid,right=(row[q][2] for q in (j-5,j,j+2))
                    assert mid < (2*left+5*right)/7
                    if k>=2:
                        assert mid<min(left,right)
print("nine perturbed folds and their ink anchors verified")
hem=f.lower_parts()["A-skirt-front"].grid[-1]
dx=[b[0]-a[0] for a,b in zip(hem,hem[1:])]
print("binding samples",len(hem),"minimum horizontal advance",min(dx))
