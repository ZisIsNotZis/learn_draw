"""Hold belt and wrist fixed while the near knee rises."""
from pathlib import Path
import sys
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-coil'))
from check import inspect, clearance, f

belt = [f.belt(i/24,t) for i in range(25) for t in (0,1)]
wrist = f.arm_chain()[-1]
for angle in (9,6,0,3):
    with patch.dict(f.LAYOUT, f.flex(f.poise(1.),angle)):
        assert belt == [f.belt(i/24,t) for i in range(25) for t in (0,1)]
        assert wrist == f.arm_chain()[-1]
        hits,*points=inspect()
        print(angle,hits,points,flush=True)
        assert not hits
        assert clearance.test(tuple(f.lower_parts())+('A-bodice-upper','A-blouse-fall-far','A-blouse-fall-near'))
