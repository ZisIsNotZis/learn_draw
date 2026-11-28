#!/usr/bin/env python3
"""Rebuild both pond plates on CPU and verify the frozen files and contrast."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent
SIZE = (640, 460)
FILES = {
    'artwork.svg': 'ef95618d86896d82ab227f00772b721c9771a9429759e93da55ffbff979e677e',
    'artwork.png': '7f32eafd0887f1d04778af3b7dea16387b7135c2fa12c16237f9c74660ff0fd9',
    'control.svg': '4c3217d474c12cce9986274fc5b38b9b939391a2b909d725bf24f3bcc28c570f',
    'control.png': '48ff07a74f9c0a6147dd74c08efa26fbed6eaf538778daa5ece91fcde0534ca4',
}


def fail(message):
    raise SystemExit(f'FAIL: {message}')


def digest(path):
    if not path.is_file():
        fail(f'missing {path}')
    return sha256(path.read_bytes()).hexdigest()


def contrast(directory):
    with Image.open(directory / 'artwork.png') as art, Image.open(directory / 'control.png') as control:
        if art.size != SIZE or control.size != SIZE:
            fail(f'expected {SIZE}; got {art.size} and {control.size}')
        a, b = art.convert('RGB'), control.convert('RGB')
    delta = ImageChops.difference(a, b)
    peak = ImageChops.lighter(ImageChops.lighter(*delta.split()[:2]), delta.getchannel('B'))
    mask = peak.point([0] * 5 + [255] * 251)
    changed = mask.histogram()[255]
    extent = mask.getbbox()
    if changed < 2000 or extent is None:
        fail(f'no substantial depth contrast ({changed} pixels)')
    x0, y0, x1, y1 = extent
    if not (300 <= x0 < x1 <= 425 and 200 <= y0 < y1 <= 246):
        fail(f'depth contrast escaped the fish/leaf junction: {extent}')
    for xy, art_rgb, control_rgb in (
        ((400, 220), (112, 156, 121), (239, 118, 89)),
        ((378, 218), (112, 156, 121), (183, 72, 69)),
    ):
        if (a.getpixel(xy), b.getpixel(xy)) != (art_rgb, control_rgb):
            fail(f'expected the leaf/fish color swap at {xy}')
    print(f'{SIZE[0]}x{SIZE[1]}: {changed} pixels shifted by >4 RGB levels at {extent}; '
          f'all nonzero differences within {peak.getbbox()}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--evidence', type=Path, default=ROOT / 'evidence',
                        help='directory holding the four frozen evidence files')
    args = parser.parse_args()
    for name, expected in FILES.items():
        if digest(args.evidence / name) != expected:
            fail(f'frozen evidence hash mismatch: {name}')
    with TemporaryDirectory(prefix='pond-') as temp:
        out = Path(temp)
        result = subprocess.run([sys.executable, '-B', str(ROOT / 'build.py'), '--out', str(out)])
        if result.returncode:
            fail(f'CPU build exited {result.returncode}')
        for name, expected in FILES.items():
            if digest(out / name) != expected:
                fail(f'rebuilt hash mismatch: {name} (check source and local raster stack)')
        contrast(out)
    print('PASS: both SVGs and both PNGs rebuilt byte-for-byte on CPU')


if __name__ == '__main__':
    main()
