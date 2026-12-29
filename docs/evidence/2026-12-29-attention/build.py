"""Four display states of the same head. No reference input."""
import sys
from pathlib import Path
from source.full import figure as f,assemble_full
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-globe'))
import exposure
code=sys.argv[1]
out=Path(sys.argv[2])
drop,lid={'82':(.29,.43),'31':(.54,.43),'67':(.29,.78),'45':(.54,.78)}[code]
with patch.dict(f.LAYOUT,gaze_drop=drop,lid_closure=lid):
    scene=f.build()
    assert set(scene['parts'])==f.declared_parts()
    faces=assemble_full.scene_faces(scene)
    exposure.yaw,exposure.roll=f.LAYOUT['head_turn'],f.LAYOUT['eye_roll']
    for side in ('left','right'):
        exposure.inspect(side,scene['parts'],faces)
    svg,info=assemble_full.render_svg(scene)
    (out/(code+'.svg')).write_text(svg)
    print(len(f.OBJECTS),info['marks'])
