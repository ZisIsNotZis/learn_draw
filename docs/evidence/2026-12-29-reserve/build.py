"""Sample the same performance with the head, clothing and camera fixed."""
from pathlib import Path
import runpy
import sys
from source.full import figure as f
from unittest.mock import patch
key,out=sys.argv[1:]
script=Path(__file__).resolve().parents[1]/'2026-12-28-pitch/study.py'
sys.argv=[str(script),'base',str(Path(out)/(key+'.svg'))]
with patch.dict(f.LAYOUT,reserve={'35':.55,'82':1.}[key]):
    runpy.run_path(str(script))
