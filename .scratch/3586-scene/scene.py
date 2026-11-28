"""CPU scene adapter for the frozen Before the Last Bus painting."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

REVISION = '3c1d307041ec752f0a21675717ba6d3118bab073'
SCRATCH = Path(__file__).resolve().parent.parent
FROZEN = SCRATCH / '3567-creator' / 'frozen'
TOOLKIT = SCRATCH / '3567-transfer' / 'toolkit'

# Bounds in the SVG viewBox (not the native PNG pixel grid).
PARTS = {
    'fox': (567, 473, 892, 598),
    'side-glass': (696, 145, 846, 588),
    'post': (659, 166, 710, 643),
}

SIDE = '<g clip-path="url(#side)">\n'
FOX = '<g clip-path="url(#v-fox)">\n'
POST = '<g clip-path="url(#v-post)">\n'


def _frozen_file(path: Path, digest: str) -> bytes:
    data = path.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f'{path} does not match the published {REVISION} asset')
    return data


def _side_surface(rain: str) -> str:
    # The wet surface has a thin reflected light band parallel to its sill,
    # not an opaque crossing bar. Use the original lower pane corners as
    # anchors; work a little above the sill so the band can cross the back.
    def reflection(inset: float) -> str:
        return f'M696 {588-inset:g}L837 {510-inset:g}'

    return (
        '<g id="side-glass-surface" clip-path="url(#side)">\n'
        '  <!-- Cool transmission of the wet glass; the fox remains readable. -->\n'
        '  <path d="M696 174L846 145L837 510L696 588Z" fill="#73949a" opacity=".12"/>\n'
        '  <!-- Narrow reflected light, with a faint soft lower edge. -->\n'
        f'  <path d="{reflection(19)}" fill="none" stroke="#8eaba5" stroke-width="4.5" opacity=".23"/>\n'
        f'  <path d="{reflection(20)}" fill="none" stroke="#bdd0be" stroke-width="1.65" opacity=".79"/>\n'
        f'{rain}'
        '</g>\n'
    )


def _with_relation(svg: str, relation: str) -> str:
    # The first side clip holds backdrop/reflected color; the second holds the
    # raindrops. Move only the surface texture into the transparent layer.
    before_side, backdrop, rain_and_rest = svg.split(SIDE)
    rain, rest = rain_and_rest.split('</g>\n', 1)
    before_fox, fox_and_rest = rest.split(FOX)
    fox, after_fox = fox_and_rest.split(POST)
    pane = _side_surface(rain)
    fox = FOX + fox
    ordered = pane + fox if relation == 'front' else fox + pane
    return before_side + SIDE + backdrop + before_fox + ordered + POST + after_fox


def _cpu_raster(svg: str, png: Path) -> None:
    # Reuse the exact published CPU rasterizer; loading it needs the neighboring
    # vector_visibility module. Do not add either publication directory to the
    # caller's import search path permanently.
    spec = spec_from_file_location('_late_stop_limb', TOOLKIT / 'limb.py')
    assert spec is not None and spec.loader is not None
    toolkit = module_from_spec(spec)
    import_path = sys.path[:]
    try:
        spec.loader.exec_module(toolkit)
    finally:
        sys.path[:] = import_path
    toolkit.raster(svg, png, 1200, 840)


def render(relation: str, svg_path: Path, png_path: Path) -> None:
    """Write the published plate or an edited front/behind plate and its SVG."""
    if relation not in ('published', 'front', 'behind'):
        raise ValueError(f'unknown fox–glass relation: {relation!r}')
    baseline = _frozen_file(FROZEN / 'late-stop.svg', '7242b8560d1c7c51fa0618431322b061982353bf2a651e925780ddb20b1c507b')
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    png_path.parent.mkdir(parents=True, exist_ok=True)
    if relation == 'published':
        png = _frozen_file(FROZEN / 'late-stop.png', 'e180579b6e4b474d5aea5f214e092a293cfd8cef9183b728bb19083ba8021e05')
        svg_path.write_bytes(baseline)
        png_path.write_bytes(png)
    else:
        svg = _with_relation(baseline.decode('utf-8'), relation)
        _cpu_raster(svg, png_path)
        svg_path.write_bytes(svg.encode('utf-8'))
