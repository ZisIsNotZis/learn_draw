"""Negative control. Restore the late neck flare in memory, without editing sources."""
from source.full import figure as f
import inspect
from pathlib import Path
import runpy
import sys
from unittest.mock import patch

original=inspect.getsource(f.head_parts)
early="lerp2(start,stand,.58)[1]"
assert original.count(early)==1
scope=vars(f).copy()
exec(original.replace(early,"stand[1]"),scope)
with patch.object(f,"head_parts",scope["head_parts"]),patch.object(sys,"argv",["neck.py"]):
    try:
        runpy.run_path(str(Path(__file__).with_name("neck.py")))
    except AssertionError as ex:
        assert ex.__traceback__.tb_next is not None
        last=ex.__traceback__
        while last.tb_next:
            last=last.tb_next
        assert last.tb_frame.f_locals.get("misses")
        print("late flare rejected by collar samples")
    else:
        raise AssertionError("collar misses went undetected")
