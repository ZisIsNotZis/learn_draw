"""Compare the shoulder seats and neck under the same turn and arm swing."""
from unittest.mock import patch
from source.full import figure as f

from importlib.util import spec_from_file_location, module_from_spec
import sys

spec=spec_from_file_location("source.full.ringlet",sys.argv[1])
control=module_from_spec(spec)
sys.modules[spec.name]=control
spec.loader.exec_module(control)

for yaw in (26,31,36):
    with patch.dict(f.LAYOUT,turn=yaw), patch.dict(control.LAYOUT,turn=yaw):
        trial=f.build()["parts"]
        base=control.build()["parts"]
        for name in ("A-bodice-upper","A-hand","A-arm","A-hair-lock-right","A-skirt-front"):
            assert base[name].grid==trial[name].grid,name
        for name in ("A-left-sleeve","A-right-sleeve","A-left-cuff","A-right-cuff","A-face"):
            def world(part):
                return [part.frame.support().local_to_world(pt) for pt in part.outline]
            assert world(base[name])==world(trial[name]),name
        assert world(base["A-neck"])!=world(trial["A-neck"])
        print(yaw,"fixed shirt, arm, hand, sleeves, cuffs, face, curl and skirt")
