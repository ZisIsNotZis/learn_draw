"""Follow the same three material samples as the two knees rise together."""
from pathlib import Path
from unittest.mock import patch
import math
import sys

root = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(root / folder) for folder in
                ('2026-12-26-facing', '2026-12-25-border')]
from clearance import test
from motion import garment, sample
from source.full import figure as f

rest = f.poise(1.)
pivot = f.pelvis_back()
with patch.object(f, 'LAYOUT', rest):
    base = garment()
    anchors = sample(base)
    wrist = f.arm_chain()[-1]

for angle in (0, 3, 6, 9, 12, 15):
    with patch.object(f, 'LAYOUT', f.flex(rest, angle)):
        for a, b in zip(rest['lap_supports'], f.LAYOUT['lap_supports']):
            assert math.isclose(math.dist(a, pivot), math.dist(b, pivot))
        assert f.pelvis_back() == pivot
        assert math.dist(f.arm_chain()[-1], wrist) < .2
        moved = garment()
        assert len(moved) == len(base)
        hits = sample(moved, anchors)
        assert all(hit for _, _, hit, _ in hits)
        assert [h[3] for h in hits] == [f.BORDER_BLUE, f.PALE_BLUE, f.BORDER_BLUE]
        assert hits[0][1] < hits[1][1] < hits[2][1]
        print(angle, hits, flush=True)
        assert test(tuple(f.lower_parts()))
