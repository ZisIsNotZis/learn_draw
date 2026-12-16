"""Prove ink attachment independently of the material-coordinate sampler."""
from unittest.mock import patch
from source.full import figure as f, assemble_full
from source.lines import Occluders,visible_runs_of_mark,densify
from scripts.vector_visibility import depth_plane
from hashlib import sha256


def on_face(point,tri):
    x,y,z=point
    a,b,c=depth_plane(tri)
    if abs(a*x+b*y+c-z)>1e-8:
        return False
    return all((u-p)*(y-q)-(v-q)*(x-p)>=-1e-7
               for (p,q,_),(u,v,_) in zip(tri,tri[1:]+tri[:1]))


def attached(points,faces):
    # Both endpoints must belong to ONE convex face, not just the mesh.
    for p,q in zip(points,points[1:]):
        assert any(on_face(p,t) and on_face(q,t) for t in faces), (p,q)


def check(parts):
    dark=parts["A-skirt-teal"]
    marks={name.removeprefix("A-skirt-"):pts for name,owner,_,pts,_ in f.lap_marks(parts)
           if owner==dark.name}
    faces=[list(t) for t,_,_ in dark.faces()]
    for pts in marks.values():
        attached(pts,faces)
    assert marks["ridge"][-1]==marks["valley-knee"][0]
    for site,j in zip(("knee","hip"),f.TRAIN_VALLEYS):
        valley,lip=marks["valley-"+site],marks["lip-"+site]
        assert valley[0]==lip[0] and valley[0] in [row[j] for row in dark.grid]
        assert lip[-1] in [row[j+2] for row in dark.grid]
    return marks,faces


base=f.LAYOUT["lap_supports"]
for i in range(3):
    for dy in (-8,0,8):
        supports=list(base)
        x,y=supports[i]
        supports[i]=(x,y+dy)
        with patch.dict(f.LAYOUT,lap_supports=supports):
            check(f.lower_parts())
scene=f.build()
marks,faces=check(scene["parts"])
bad=list(marks["ridge"])
x,y,z=bad[1]
bad[1]=(x,y,z+.001)
try:
    attached(bad,faces)
except AssertionError:
    print("nine perturbations passed, raised point rejected")
else:
    raise AssertionError("floating ink accepted")
world=assemble_full.scene_faces(scene)
print("faces",sha256(repr(world).encode()).hexdigest())
occ=Occluders(world)
for name,pts in marks.items():
    samples=densify(pts)
    def xy(i):
        x,y,z=samples[i]
        return round(x),round(f.HEIGHT-y)
    runs=visible_runs_of_mark(pts,occ)
    print(name,xy(0),xy(-1),[(xy(i),xy(j)) for i,j in runs])
    assert runs
    if name=="ridge":
        assert runs[-1][-1]==len(samples)-1
    else:
        assert (runs[0][0]==0)==name.endswith("knee")
for key in ("knee","hip"):
    p=marks["valley-"+key][0]
    names={owner for tri,_,owner in world
           if owner!="A-skirt-teal" and Occluders([(tri,None,owner)]).occluded(*p)}
    print(key,names)
    assert names==({"A-skirt-front"} if key=="hip" else set())

# Identify every intervening material, including any hidden middle run.
from itertools import groupby
owners={owner:Occluders([q for q in world if q[2]==owner]) for owner in f.lower_parts()}
def covers(p):
    return tuple(k for k,mesh in owners.items() if mesh.occluded(*p))
sequence=[(key,len(list(group))) for key,group in groupby(densify(marks["ridge"]),covers)]
print("ridge occluders",sequence)
assert "A-fold-cream" in sequence[0][0]
