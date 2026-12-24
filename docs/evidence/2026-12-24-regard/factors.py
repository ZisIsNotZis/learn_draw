"""Check the two gaze operations on actual projected vertices, independent of paint."""
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import sys
from unittest.mock import patch
from math import dist

def load(i,path):
    spec = spec_from_file_location("source.full.model"+str(i),path)
    f = module_from_spec(spec)
    sys.modules[spec.name] = f
    spec.loader.exec_module(f)
    return f

def geometry(f, yaw, roll):
    with patch.dict(f.LAYOUT, head_turn=yaw, eye_roll=roll):
        data = f.build()["parts"]
        def vertices(p):
            if hasattr(p, "grid"):
                return p.grid
            return tuple(p.frame.support().local_to_world(q) for q in p.outline)
        return {k:vertices(p) for k,p in data.items()}

models = [load(i,path) for i,path in enumerate(sys.argv[1:])]
for yaw,roll in product((32,29,35),(-2,1,4)):
    base,low,rise,both = [geometry(f,yaw,roll) for f in models]
    def delta(p,q):
        assert p.keys()==q.keys()
        return {k for k in p if p[k]!=q[k]}
    pupils = {"A-pupil-left","A-pupil-right"}
    assert delta(base,low)==delta(rise,both)==pupils
    assert delta(base,rise)==delta(low,both)
    changes = [tuple(y-x for x,y in zip(a,b))
               for p,q in ((base,low),(rise,both)) for k in pupils
               for a,b in zip(p[k],q[k],strict=True)]
    assert max(dist(c,changes[0]) for c in changes)<1e-8
    print(yaw,roll,changes[0],sorted(delta(base,rise)))
