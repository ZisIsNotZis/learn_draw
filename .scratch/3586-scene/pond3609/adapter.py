"""CPU-only, two-state editor adapter for the published 叶下 (Under the Leaf)."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

BASELINE = Path(__file__).resolve().parents[2] / '3546-pond'
CROP = (205, 125, 466, 293)  # PNG pixels; right and bottom exclusive.
SHIFT = (-75, -18)  # SVG/PNG pixels: positive x is right, positive y is down.


def _load_generator():
    spec = spec_from_file_location('_under_leaf_baseline', BASELINE / 'build.py')
    generator = module_from_spec(spec)
    # The frozen generator and vendor modules expect top-level imports and
    # adjust sys.path. Keep that setup local to loading the scene.
    search = sys.path[:]
    was_no_cache = sys.dont_write_bytecode
    vendor_names = ('limb', 'vector_visibility')
    saved = {name: sys.modules.pop(name) for name in vendor_names if name in sys.modules}
    try:
        sys.dont_write_bytecode = True
        spec.loader.exec_module(generator)
    finally:
        sys.path[:] = search
        sys.dont_write_bytecode = was_no_cache
        for name in vendor_names:
            sys.modules.pop(name, None)
        sys.modules.update(saved)
    return generator


def _translate_lily(cels, shift):
    dx, dy = shift
    cels.faces = [
        (tuple((x + dx, y + dy, z) for x, y, z in tri), ink, name)
        if name.startswith('main-lily-') else (tri, ink, name)
        for tri, ink, name in cels.faces
    ]
    return cels


def render(state, svg_path, png_path):
    """Emit the frozen release bytes or solve a new crop-independent full frame."""
    if state not in ('published', 'peek'):
        raise ValueError(f'Unknown scene state: {state!r}')
    svg_path, png_path = Path(svg_path), Path(png_path)
    outputs = {svg_path.resolve(), png_path.resolve()}
    if len(outputs) != 2 or any(path.is_relative_to(BASELINE.resolve()) for path in outputs):
        raise ValueError('Use two distinct output paths outside the frozen publication directory')
    if state == 'published':
        svg_path.write_bytes((BASELINE / 'evidence/artwork.svg').read_bytes())
        png_path.write_bytes((BASELINE / 'evidence/artwork.png').read_bytes())
        return
    if not __debug__:
        raise RuntimeError('CPU rasterizer requires Python assertions (do not use -O)')
    generator = _load_generator()
    svg = _translate_lily(generator.scene(), SHIFT).page(reverse=False)
    generator.raster(svg, png_path, generator.W, generator.H)
    svg_path.write_text(svg, encoding='utf8')
