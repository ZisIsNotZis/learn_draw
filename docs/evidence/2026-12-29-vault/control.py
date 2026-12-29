"""Hold both arched lids and the brow and lip action, restore original gaze."""
from pathlib import Path
import runpy
import sys
from source.full import figure as f
from unittest.mock import patch
script=Path(__file__).resolve().parents[1]/'2026-12-28-pitch/study.py'
sys.argv=[str(script),'base',sys.argv[1]]
with patch.dict(f.LAYOUT,follow=0.):
    runpy.run_path(str(script))
