#!/usr/bin/env python3
"""Verify the local published inputs and the edited full-frame geometry/raster."""
import argparse
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

import numpy as np
from PIL import Image, ImageFilter

import adapter

REVISION = 'c0170171141a0f44b139a5a2e724e40225c1a61b'
HASHES = {
    'build.py': 'ef22058327ff2503441efff6f581f0ded67601733e16bba8df5392783c1da12c',
    'vendor/limb.py': '6cc0aebe0675dca1be6eab73af2a8345562076114cb5d6f891473ef994fc58d6',
    'vendor/vector_visibility.py': 'fa4c31acf8ffc622352d1feb192e4adddc7931be9cdfc046fda70b1f4d23d3fa',
    'evidence/artwork.svg': 'ef95618d86896d82ab227f00772b721c9771a9429759e93da55ffbff979e677e',
    'evidence/artwork.png': '7f32eafd0887f1d04778af3b7dea16387b7135c2fa12c16237f9c74660ff0fd9',
    'evidence/control.svg': '4c3217d474c12cce9986274fc5b38b9b939391a2b909d725bf24f3bcc28c570f',
    'evidence/control.png': '48ff07a74f9c0a6147dd74c08efa26fbed6eaf538778daa5ece91fcde0534ca4',
}
LEAF = 'main-lily-'


def rgb(path):
    with Image.open(path) as image:
        return np.array(image.convert('RGB'), dtype=np.int16)


def areas(svg):
    """Measure the projected fill areas of the solver's polygon subpaths."""
    out = {}
    for elem in ET.fromstring(svg):
        part = elem.get('id', '')
        if not part.startswith('red-fish-') or 'd' not in elem.attrib:
            continue
        out[part] = 0.
        for section in elem.get('d').split('Z'):
            coords = [float(t) for t in section.split() if t not in ('M', 'L')]
            xy = list(zip(coords[::2], coords[1::2]))
            out[part] += abs(sum(x * v - y * u for (x, y), (u, v) in zip(xy, xy[1:] + xy[:1]))) / 2
    eye = sum(area for part, area in out.items() if part.startswith('red-fish-eye'))
    body = sum(area for part, area in out.items()
               if not part.startswith(('red-fish-eye', 'red-fish-tail-', 'red-fish-pectoral-')))
    return eye, body


def main():
    if not __debug__:
        raise SystemExit('CPU rasterizer requires Python assertions (do not use -O)')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, help='Optionally keep the compared PNGs, crops and SVGs')
    args = parser.parse_args()
    for rel, digest in HASHES.items():
        assert sha256((adapter.BASELINE / rel).read_bytes()).hexdigest() == digest, (REVISION, rel)

    g = adapter._load_generator()
    before = g.scene()
    after = adapter._translate_lily(g.scene(), adapter.SHIFT)
    assert before.background == after.background, 'background marks changed'
    assert len(before.faces) == len(after.faces), 'face count changed'
    leaf_faces = 0
    dx, dy = adapter.SHIFT
    assert dx or dy, 'no edit'
    for (old, ink, part), (new, new_ink, new_part) in zip(before.faces, after.faces):
        assert (ink, part) == (new_ink, new_part), 'material or component changed'
        if part.startswith(LEAF):
            leaf_faces += 1
            assert new == tuple((x + dx, y + dy, z) for x, y, z in old), 'not a pure leaf translation'
        else:
            assert old == new, f'non-leaf face changed: {part}'
    assert leaf_faces > 0
    x0, y0, x1, y1 = adapter.CROP
    assert 0 <= x0 < x1 <= g.W and 0 <= y0 < y1 <= g.H

    with TemporaryDirectory() as temp:
        tmp = Path(temp)
        for state in ('published', 'peek'):
            adapter.render(state, tmp / f'{state}.svg', tmp / f'{state}.png')
        for extension in ('svg', 'png'):
            output = tmp / f'published.{extension}'
            original = adapter.BASELINE / 'evidence' / f'artwork.{extension}'
            assert output.read_bytes() == original.read_bytes(), 'published state is not the release bytes'
        before_svg = before.page(reverse=False)
        assert before_svg.encode() == (tmp / 'published.svg').read_bytes(), 'published SVG did not rebuild'
        g.raster(before_svg, tmp / 'rebuild.png', g.W, g.H)
        assert (tmp / 'rebuild.png').read_bytes() == (tmp / 'published.png').read_bytes(), 'published CPU PNG did not rebuild'
        after_svg = (tmp / 'peek.svg').read_text(encoding='utf8')
        assert after_svg == after.page(reverse=False), 'peek did not solve the moved leaf at original depths'

        # Removing the leaf is a diagnostic only. Its RGB and projected areas
        # distinguish actual occlusion from a dark dorsal color or a tangency.
        reference = g.scene()
        reference.faces = [face for face in reference.faces if not face[2].startswith(LEAF)]
        ref_svg = reference.page(reverse=False)
        eye_ref, body_ref = areas(ref_svg)
        eye_before, body_before = areas(before_svg)
        eye_after, body_after = areas(after_svg)
        hidden_before, hidden_after = body_ref - body_before, body_ref - body_after
        assert eye_before == 0 and eye_after >= .85 * eye_ref > 0, 'eye did not become readable'
        assert 550 <= hidden_after < hidden_before, 'too little residual fish-body occlusion'
        g.raster(ref_svg, tmp / 'no-leaf.png', g.W, g.H)
        bare, old, new = (rgb(tmp / f'{state}.png') for state in ('no-leaf', 'published', 'peek'))

        def pixel(image, x, y):
            assert x0 <= x < x1 and y0 <= y < y1, 'diagnostic point outside fixed crop'
            return tuple(image[y, x])

        assert pixel(new, 390, 212) == pixel(bare, 390, 212) == (53, 31, 45)
        assert pixel(old, 390, 212) == (112, 156, 121), 'published eye should be behind leaf'
        assert pixel(new, 411, 218) == pixel(bare, 411, 218) == (239, 118, 89), 'snout should remain readable'
        assert pixel(new, 347, 212) == (112, 156, 121) and pixel(bare, 347, 212) == (183, 72, 69), 'leaf edge no longer occludes dorsal interior'

        # Allow a two-pixel antialiasing margin around either rasterized silhouette.
        allowed = np.zeros((g.H, g.W), dtype=bool)
        for plate in (before, after):
            leaf = g.Cels()
            leaf.faces = [face for face in plate.faces if face[2].startswith(LEAF)]
            g.raster(leaf.page(reverse=False), tmp / 'mask.png', g.W, g.H)
            with Image.open(tmp / 'mask.png') as im:
                allowed |= np.array(im.getchannel('A').filter(ImageFilter.MaxFilter(5))) > 0
        diff = np.max(abs(old - new), axis=-1)
        # The solver tessellates clipped fills; one RGB level of edge AA can
        # differ even outside the occluder (observed on one dorsal pixel).
        outside = diff[~allowed]
        assert outside.max(initial=0) <= 1 and np.count_nonzero(outside) <= 12, 'difference escaped both leaf silhouettes'
        ys, xs = np.where(diff > 4)
        bounds = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
        assert (old[:72] == new[:72]).all(), 'upper background changed'
        print(f'Eye: {eye_before:.2f} -> {eye_after:.2f} / {eye_ref:.2f} px² visible')
        print(f'Fish body occluded: {hidden_before:.2f} -> {hidden_after:.2f} px² (excluding eye and fins)')
        print(f'RGB changes: {np.count_nonzero(diff):,} pixels; >4: {len(xs):,} in {bounds}; '
              f'outside dilated leaf union: {np.count_nonzero(outside)} pixel(s), max channel delta {outside.max(initial=0)}')
        if args.out:
            if args.out.resolve().is_relative_to(adapter.BASELINE.resolve()):
                parser.error('--out must be outside the frozen publication directory')
            args.out.mkdir(parents=True, exist_ok=True)
            for state in ('published', 'peek'):
                for extension in ('svg', 'png'):
                    name = f'{state}.{extension}'
                    (args.out / name).write_bytes((tmp / name).read_bytes())
                with Image.open(tmp / f'{state}.png') as im:
                    im.crop(adapter.CROP).save(args.out / f'{state}-crop.png')
    print(f'PASS: {REVISION[:8]} published bytes rebuild on CPU; leaf alone moves, eye shows, fish stays behind')


if __name__ == '__main__':
    main()
