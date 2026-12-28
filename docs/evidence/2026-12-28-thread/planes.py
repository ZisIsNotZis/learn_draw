"""Both new facial returns must stay inside the jaw throughout the action."""
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import edges,crosses,inside
for step in range(9):
    with patch.dict(f.LAYOUT,f.respond(step/8)):
        parts=f.build()['parts']
        face=parts['A-face'].outline
        for name in ('A-nose-plane','A-lip-plane'):
            loop=parts[name].outline
            assert all(inside(face,p) for p in loop)
            assert not any(crosses(a,b) for a in edges(loop) for b in edges(face))
            assert not any(crosses(a,b) for a in edges(loop) for b in edges(loop) if set(a).isdisjoint(b))
            mouth=parts['A-mouth'].outline
            assert not any(crosses(a,b) for a in edges(loop) for b in edges(mouth))
    print(step,'inside')
