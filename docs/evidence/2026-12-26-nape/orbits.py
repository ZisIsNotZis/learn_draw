"""Check two alternative sources of apparent pupil separation on the full head."""
import math
from unittest.mock import patch
from pathlib import Path
import sys
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import inside

# A longer transverse span at fixed yaw competes with turning towards
# the viewer. Orbit height and forward reach are unchanged.
for yaw,span in ((35,.69),(29,.69),(35,.74)):
    def orbit(sign):
        return f.skull_point(sign*span,-.30*math.sin(f.ORBIT_ARC),.30*math.cos(f.ORBIT_ARC))
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=-2),patch.object(f,'orbit',orbit):
        parts=f.build()['parts']
        face=parts['A-face'].outline
        outside={k:sum(not inside(face,p) for p in part.outline)
                 for k,part in parts.items() if k.startswith(('A-eye-','A-lash-','A-socket-','A-lower-lid-','A-upper-lid-'))}
        print(yaw,span,round(math.dist(orbit(-1),orbit(1)),2),
              tuple(round(v,1) for v in f.skull_point(0,.39,1.)),
              {k:n for k,n in outside.items() if n})
