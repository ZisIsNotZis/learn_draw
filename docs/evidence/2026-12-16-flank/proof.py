"""Perturb the lateral support independently of the pelvis, test actual ink and fill."""
from pathlib import Path
from unittest.mock import patch
from contextlib import redirect_stdout
import io
import hashlib
import runpy
from source.full import figure as f, assemble_full

def fixed():
    scene=f.build()
    cloth=f.lower_parts()
    return [face for face in assemble_full.scene_faces(scene) if face[2] not in cloth]

if "seat_depth" not in f.LAYOUT:
    print(hashlib.sha256(repr(fixed()).encode()).hexdigest())
    raise SystemExit

base=fixed()
print(hashlib.sha256(repr(base).encode()).hexdigest())
far,near,(x,y)=f.LAYOUT["lap_supports"]
probe=Path(__file__).resolve().parent.parent/"2026-12-16-hand/visibility.py"
for shift in (-8,0,8):
    with patch.dict(f.LAYOUT,lap_supports=(far,near,(x+shift,y)),seat_depth=f.LAYOUT["seat_depth"]-shift):
        assert fixed()==base
        with redirect_stdout(io.StringIO()):
            data=runpy.run_path(str(probe))
        palm=data["actual"]["A-hand"]
        free=data["clear"]["A-hand"]
        arm,hand,little=(data["runs"][name] for name in ("A-arm-side-1","A-hand-side-1","A-finger-4-side-1"))
        print(shift,round(palm),round(free),len(arm),len(hand),len(little))
        assert 0<palm<free
        assert len(arm)==len(hand)==len(little)==1
        assert arm[0][1]==hand[0][0] and hand[0][1]==little[0][0]
        assert 0<data["actual"]["A-finger-4"]<data["clear"]["A-finger-4"]
