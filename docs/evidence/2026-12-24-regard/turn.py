"""Measure the sagittal chain and audit moving surfaces against the control."""
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as trial
from source.parts.frames import face_normal_z
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-gaze"))
from containment import inspect, crosses, edges
from itertools import combinations

spec = spec_from_file_location("source.full.base",sys.argv[1])
base = module_from_spec(spec)
sys.modules[spec.name] = base
spec.loader.exec_module(base)

def vertices(p):
    if hasattr(p, "grid"):
        return p.grid
    return tuple(p.frame.support().local_to_world(q) for q in p.outline)

def check(f):
    scene = f.build()
    parts = scene["parts"]
    shared = set(vertices(parts["A-neck"])) & set(vertices(parts["A-face"]))
    assert len(shared) == 7
    errors = inspect(parts)
    assert not errors, (pose, errors)
    for name in ("A-face","A-neck"):
        assert not any(crosses(e,h) for e,h in combinations(edges(parts[name].outline),2)), (pose,name)
    assert all(face_normal_z(*t)>0 for t,_,_ in parts["A-hair-back"].faces())
    return parts

for yaw, roll, pitch in product((32,29,35),(-2,1,4),(9,6,12)):
    pose = dict(head_turn=yaw,eye_roll=roll,nod=pitch)
    with patch.dict(base.LAYOUT,**pose),patch.dict(trial.LAYOUT,**pose):
        p,q = check(base),check(trial)
        changed = sorted(k for k in p if vertices(p[k]) != vertices(q[k]))
        print(yaw,roll,pitch,changed)
        if (yaw,roll,pitch)==(32,-2,9):
            for f in (base,trial):
                print("axis", f.facial_axis(), "orbits", f.orbit(-1), f.orbit(1))
