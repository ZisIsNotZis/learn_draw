"""Compare the fixed attachments and follow the crease across shoulder turns."""
from importlib.util import module_from_spec, spec_from_file_location
import sys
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
key = "A-bodice-upper"
for turn in range(26, 37):
    (_, a), (_, b), (scene, c) = [build(f, turn) for f in models]
    assert a.keys() == b.keys() and b == c
    assert {k for k in a if a[k] != b[k]} == {key}
    assert a[key][:9] == b[key][:9] and a[key][-1] == b[key][-1]
    mark, = [pts for name, _, _, pts, _ in scene["sheet_marks"] if name == "A-blouse-flank"]
    triangles = tuple(t for t, _, _ in scene["parts"][key].faces())
    for p, q in zip(mark, mark[1:]):
        assert sum(p in t and q in t for t in triangles) == 2
    runs = visible_runs_of_mark(mark, Occluders(assemble_full.scene_faces(scene)))
    print(turn, runs, len(densify(mark)))
    assert tuple(runs) == ((0, len(densify(mark))-1),)
