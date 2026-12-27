"""Hold the hip and heel, elevate the forward knee through its range."""
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f
from source.parts.frames import face_normal_z
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/'2026-12-26-facing'),str(root/'2026-12-27-panel')]
from clearance import test
from ownership import audit

for t in (0,.5,1):
    with patch.dict(f.LAYOUT,f.seated(t)):
        s=f.build()
        for key in ('A-hand','A-thumb','A-finger-1','A-arm','A-blouse-fall-near','A-blouse-fall-far','A-bodice-upper'):
            assert all(face_normal_z(*q)>0 for q,_,_ in s['parts'][key].faces()),key
        assert test((*f.lower_parts(),'A-hand','A-thumb','A-finger-1'))
        grip=audit(s,{'A-hand','A-thumb',*(f'A-finger-{i}' for i in range(1,5))})
        assert grip['A-hand','A-skirt-teal'] and grip['A-hand','air']
        assert grip['A-thumb','A-skirt-teal'] and not grip['A-thumb','air']
        waist=audit(s,{'A-blouse-fall-near','A-blouse-fall-far'})
        for side in ('near','far'):
            panel='A-blouse-fall-'+side
            assert waist[panel,'A-waist-band'] and waist[panel,'A-bodice-upper']
            assert not any(key==panel and 'skirt' in below for key,below in waist)
