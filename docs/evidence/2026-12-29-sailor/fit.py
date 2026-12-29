from source.full import figure as f
from pathlib import Path
from unittest.mock import patch
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-facing'))
from clearance import test
for step in (0,8,4,1,2,3,5,6,7):
    with patch.dict(f.LAYOUT,f.respond(step/8)):
        print(step,flush=True)
        assert test(tuple('A-'+key for key in ('neck','collar-left','collar-right','bow-ribbon','left-sleeve','right-sleeve','left-cuff','right-cuff','cuff-lining','bodice-upper','blouse-fall-near','blouse-fall-far','arm','far-arm')))
