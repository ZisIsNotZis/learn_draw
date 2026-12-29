"""Three contrasts of the same head. No reference input."""
import sys
from pathlib import Path
from source.full import figure as f,assemble_full
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-globe'))
import exposure
code=sys.argv[1]
out=Path(sys.argv[2])
turn,glance={'36':(1.,0.),'91':(0.,1.),'54':(1.,1.)}[code]
with patch.dict(f.LAYOUT,temple_turn=turn,sidelong=glance):
    scene=f.build()
    assert set(scene['parts'])==f.declared_parts()
    faces=assemble_full.scene_faces(scene)
    exposure.yaw,exposure.roll=f.LAYOUT['head_turn'],f.LAYOUT['eye_roll']
    for side in ('left','right'):
        exposure.inspect(side,scene['parts'],faces)
    if "--smoke" in sys.argv: sys.exit(0)
    svg,info=assemble_full.render_svg(scene)
    (out/(code+'.svg')).write_text(svg)
    print(len(f.OBJECTS),info['marks'])
