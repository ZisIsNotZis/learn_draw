"""Cull objects outside an upper-body study, before the ordinary depth pass."""
from source.full import figure as f, assemble_full as a
from pathlib import Path
from unittest.mock import patch
import sys
key,target=sys.argv[1:]
# All triangles and strokes that can affect the native window are retained.
# The extra margin accommodates pen widths and rounding at the boundary.
def reaches(points):
    return max(p[1] for p in points)>f.HEIGHT-528 and max(p[0] for p in points)>382
def draw():
    scene=f.build()
    faces=tuple(t for t in a.scene_faces(scene) if reaches(t[0]))
    marks=tuple(t for t in a.mark_geometry(scene) if reaches(t[-1]))
    with patch.object(a,'scene_faces',return_value=faces),patch.object(a,'mark_geometry',return_value=marks):
        svg,counts=a.render_svg(scene)
    print(key,counts,flush=True)
    Path(target).write_text(svg)
if key=='base':
    draw()
else:
    yaw,nod,roll=map(float,key.split(','))
    with patch.dict(f.LAYOUT,head_turn=yaw,nod=nod,eye_roll=roll):
        draw()
