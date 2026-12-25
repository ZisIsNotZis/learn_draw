"""Diagnostic omissions in the authored scene, before depth visibility."""
import sys
from pathlib import Path
from source.full import figure, assemble_full

mode, out = sys.argv[1:]
assert mode in ('nose', 'lip', 'both')
assert not Path('image.jpg').exists()
scene = figure.build()
if mode in ('nose', 'both'):
    marks = scene['sheet_marks']
    scene['sheet_marks'] = tuple(m for m in marks if m[0] != 'A-nose')
    assert len(scene['sheet_marks']) == len(marks)-1
if mode in ('lip', 'both'):
    del scene['parts']['A-mouth']
svg, info = assemble_full.render_svg(scene)
Path(out).write_text(svg)
