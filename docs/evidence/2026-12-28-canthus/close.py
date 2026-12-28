"""Check the closing digits against one another and the cloth throughout release."""
from source.full import figure as f
from unittest.mock import patch
from pathlib import Path
import runpy
base=Path(__file__).resolve().parents[1]
for step in range(9):
    with patch.dict(f.LAYOUT,f.respond(step/8)):
        print('response',step,flush=True)
        for test in ('16-hand/proof','16-hand/visibility','27-fan/gaps'):
            runpy.run_path(str(base/('2026-12-'+test+'.py')))
