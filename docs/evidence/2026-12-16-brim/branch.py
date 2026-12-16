"""Find the root as two actual adjacent edges without hard-coding the station."""
from source.full import figure as f
from source.parts.frames import face_normal_z
from unittest.mock import patch
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-hat"))
from crossings import conflicts
from source.lines import Occluders


def contact(parts):
    root,shade=(parts["A-hair-fall-right"+suffix].grid[0] for suffix in ("","-shade"))
    assert root[1]==shade[0]
    joint=root+shade[1:]
    rear=parts["A-hair-back"].grid
    columns=tuple(zip(*rear))
    assert any(col[i:i+3]==joint for col in columns for i in range(len(col)-2)),joint
    return joint


for roll in (-2,0,2):
    for tilt in (-2,0,2):
        with patch.dict(f.LAYOUT,hat_roll=f.LAYOUT["hat_roll"]+roll,hat_tilt=f.LAYOUT["hat_tilt"]+tilt):
            scene=f.build()
            parts=scene["parts"]
            joint=contact(parts)
            assert all(pt in parts["A-hat-brim-under"].grid[0] for pt in parts["A-hair-back"].grid[0])
            for name in ("back","fall-right","fall-right-shade"):
                # Cross-sections of the falls run from outer to inner.
                sign=1 if name=="back" else -1
                assert all(sign*face_normal_z(*tri)>0 for tri,_,_ in parts["A-hair-"+name].faces())
            hits=conflicts(scene)
            print(roll,tilt,hits)
            if "--strict" in sys.argv:
                assert not hits, (roll,tilt,hits)
            if roll==tilt==0:
                assert not hits
                occ=Occluders(parts["A-hair-lock-right"].faces())
                print("root behind cheek lock",[occ.occluded(*q) for q in joint])
