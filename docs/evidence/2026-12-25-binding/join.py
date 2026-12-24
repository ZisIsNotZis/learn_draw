"""Follow both cuff joins, the exposed rim and the supported wrist."""
from importlib.util import module_from_spec, spec_from_file_location
import sys
from math import dist
from unittest.mock import patch
from source.full import assemble_full
from source.lines import Occluders, visible_runs_of_mark, densify

def load(i, path):
    spec = spec_from_file_location(f"source.full.variant{i}", path)
    mod = module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod

def build(f, turn):
    with patch.dict(f.LAYOUT, turn=turn):
        scene = f.build()
    return scene, {k: part.grid if hasattr(part, "grid")
                   else tuple(part.frame.support().local_to_world(q) for q in part.outline)
                   for k, part in scene["parts"].items()}

models = [load(i, path) for i, path in enumerate(sys.argv[1:])]
for turn in range(26,37):
    scenes = [build(f,turn) for f in models]
    base = scenes[0][1]
    for i,(scene,parts) in enumerate(scenes):
        assert parts.keys() == base.keys()
        def displacement(key):
            if parts[key] == base[key]:
                return 0.
            if hasattr(scene["parts"][key],"grid"):
                return max(dist(p,q) for a,b in zip(parts[key],base[key],strict=True)
                           for p,q in zip(a,b,strict=True))
            return max(dist(p,q) for p,q in zip(parts[key],base[key],strict=True))
        shifts = {k:displacement(k) for k in parts}
        changed = sorted(k for k,value in shifts.items() if value>1e-8)
        if i == 2:
            for key in ("A-bodice-upper","A-blouse-fall-far","A-blouse-fall-near"):
                for old,new in zip(base[key],parts[key],strict=True):
                    assert all(dist(p[:2],q[:2])<1e-8 for p,q in zip(old,new,strict=True))
            print("shift",turn,shifts["A-bodice-upper"],base["A-bodice-upper"][0][-1],parts["A-bodice-upper"][0][-1])
            assert changed == ["A-arm","A-blouse-fall-far","A-blouse-fall-near","A-bodice-upper","A-cuff-lining","A-hair-underlock",
                               "A-right-cuff","A-right-sleeve"], changed
        if i == 1:
            assert changed == ["A-cuff-lining"]
        assert parts["A-arm"][-1] == base["A-arm"][-1]
        a,b,c,d = parts["A-right-cuff"]
        lining = parts["A-cuff-lining"]
        assert (lining[0][0],lining[0][-1],lining[-1][-1],lining[-1][0]) == (a,b,c,d)
        for p in (a,b):
            assert min(dist(p,q) for q in parts["A-right-sleeve"])<1e-8
        rim = lining[-1]
        samples = densify(rim)
        runs = visible_runs_of_mark(rim, Occluders(assemble_full.scene_faces(scene)))
        assert runs
        visible = [models[i].HEIGHT-samples[k][1] for lo,hi in runs for k in range(lo,hi+1)]
        print(turn,i,round(max(visible),1),runs,changed,flush=True)
