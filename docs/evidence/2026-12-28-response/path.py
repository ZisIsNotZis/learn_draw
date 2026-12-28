"""Check the entire seated response at nine evenly spaced poses."""
from pathlib import Path
import sys
import math
from unittest.mock import patch
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-28-swivel'))
from sweep import inspect,sample

for step in range(9):
    with patch.dict(f.LAYOUT,f.respond(step/8)):
        assert max(math.dist(a,b) for a,b in zip(sample(1.),sample(1.2)))<1e-8
        inspect()
        print(step,f.far_chain()[1],f.arm_chain()[2])
