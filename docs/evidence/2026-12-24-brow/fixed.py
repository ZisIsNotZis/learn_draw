"""Check the source of changed occlusion fragments before rendering."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
from source.full import figure as f

def load(path):
    spec = spec_from_file_location('source.full.'+Path(path).stem+"_variant", path)
    mod = module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod.build()['parts']

base = f.build()['parts']
for path in sys.argv[1:]:
    new = load(path)
    assert new.keys() == base.keys()
    changes = set()
    for k,p in base.items():
        q = new[k]
        if hasattr(p,'outline'):
            if p.outline != q.outline or p.frame != q.frame:
                changes.add(k)
        elif p.grid != q.grid:
            changes.add(k)
    print(path,sorted(changes))
    assert changes == {'A-pupil-right','A-glint-right'} or changes == {
        'A-pupil-right','A-glint-right','A-iris-right','A-iris-deep-right'}
