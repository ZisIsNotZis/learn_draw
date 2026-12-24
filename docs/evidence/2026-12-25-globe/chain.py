"""Follow both coloured layers and the pupil through the same eye turn."""
from importlib.util import module_from_spec,spec_from_file_location
from itertools import product
from math import dist
from pathlib import Path
import sys
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-gaze"))
from containment import inside,crosses,edges

def load(i,path):
    spec=spec_from_file_location("source.full.eye"+str(i),path)
    f=module_from_spec(spec)
    sys.modules[spec.name]=f
    spec.loader.exec_module(f)
    return f

def pose(f,yaw,roll,nod):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll,nod=nod):
        parts=f.build()["parts"]
    face=parts["A-face"].outline
    def vertices(part):
        if hasattr(part,"grid"):
            return part.grid
        return tuple(part.frame.support().local_to_world(q) for q in part.outline)
    for k,t in parts.items():
        if k.startswith(("A-lower-lid-","A-socket-","A-upper-lid-","A-brow-","A-lash-")):
            assert all(inside(face,q) for q in t.outline),(yaw,roll,nod,k)
            assert not any(crosses(e,h) for e in edges(face) for h in edges(t.outline)),k
    return {k:vertices(t) for k,t in parts.items()}

mods=[load(i,path) for i,path in enumerate(sys.argv[1:])]
def diff(p,q):
    return {k for k in p.keys()|q.keys() if p.get(k)!=q.get(k)}
def pair(*components):
    return {"A-"+k+"-"+s for s in ("left","right") for k in components}
for yaw,roll,nod in product((32,29,35),(-2,1,4),(9,6,12)):
    old,still,slide,vault,spot=[pose(m,yaw,roll,nod) for m in mods]
    assert diff(old,still)==pair("lower-lid","socket")
    moving=pair("iris","iris-deep","pupil")
    assert diff(still,slide)==moving
    assert diff(slide,vault)==pair("iris")
    shifts=[tuple(b-a for a,b in zip(u,v)) for k in moving
            for u,v in zip(still[k],slide[k],strict=True)]
    assert diff(vault,spot)==pair("glint")
    shifts.extend(tuple(b-a for a,b in zip(u,v)) for k in pair("glint")
                  for u,v in zip(vault[k],spot[k],strict=True))
    assert max(dist(shifts[0],s) for s in shifts)<1e-8
    for k in pair("iris"):
        assert slide[k][:36]==vault[k][:36]
    print(yaw,roll,nod,shifts[0])
