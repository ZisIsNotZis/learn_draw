"""Inspect onset of the lid over the globe, including corner returns."""
from source.full import figure as f
from unittest.mock import patch
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-globe'))
import exposure
for follow in (0.,1.):
    with patch.dict(f.LAYOUT,follow=follow):
        scene=f.build()
        parts=scene['parts']
        faces=exposure.assemble_full.scene_faces(scene)
        exposure.yaw,exposure.roll=f.LAYOUT['head_turn'],f.LAYOUT['eye_roll']
        for side in ('left','right'):
            exposure.inspect(side,parts,faces)
            path=parts['A-lash-'+side].outline[:25]
            print(side,*[round(f.HEIGHT-q.v,1) for q in path[::2]])
