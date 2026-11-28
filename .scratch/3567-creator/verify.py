#!/usr/bin/env python3
"""Check the generated visible masks, then rebuild to a new empty output."""
from hashlib import sha256
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
from xml.etree import ElementTree as ET

from paint import H, W, visibility_faces
from vector_visibility import visible_regions

HERE = Path(__file__).resolve().parent


def regions(faces):
    # Parse the exact compound M L Z outlines from the SVG visibility engine.
    def polygons(d):
        result = []
        for part in d.split('Z'):
            nums = [float(n) for n in re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:e[-+]?\d+)?', part)]
            if nums:
                result.append(list(zip(nums[::2], nums[1::2])))
        return result
    return {name: polygons(d) for d, _, name in visible_regions(faces)}


def area(polygons):
    return sum(abs(sum(ax*by-bx*ay for (ax,ay),(bx,by) in zip(p,p[1:]+p[:1])))/2 for p in polygons)


def has(polygons, x, y):
    return any(sum((ay > y) != (by > y) and x < ax + (bx-ax)*(y-ay)/(by-ay)
                   for (ax,ay),(bx,by) in zip(p,p[1:]+p[:1])) % 2 for p in polygons)


def check_geometry():
    front = regions(visibility_faces())
    reverse_list = regions(list(reversed(visibility_faces())))
    behind = regions(visibility_faces(post_depth=0))
    assert set(front) == set(reverse_list) == set(behind) == {'post', 'fox'}
    for name in front:
        assert abs(area(front[name]) - area(reverse_list[name])) < 1e-5
    for y in [502.2, 529.7, 556.3]:
        for x, coverage in [(667.25,(True,False)), (681.3,(False,True)), (698.75,(True,False))]:
            for regions_ in (front, reverse_list):
                assert tuple(has(regions_[name], x, y) for name in ('fox','post')) == coverage
        assert has(behind['fox'],681.3,y) and not has(behind['post'],681.3,y)
    assert abs(area(behind['fox']) - 355*144) < 1e-5
    print('geometry: continuous upright mask and bilateral openings; reversing input order preserves them; reversing depth fills the gap')


def check_output(frozen):
    svg_path = frozen / 'late-stop.svg'
    tree = ET.parse(svg_path)
    root = tree.getroot()
    assert (int(root.get('width')), int(root.get('height'))) == (W,H)
    assert not [n for n in tree.iter() if n.tag.rsplit('}',1)[-1] in {'text','image','script','foreignObject'}]
    assert not any('href' in k for n in tree.iter() for k in n.attrib)
    groups = [n.get('clip-path') for n in tree.iter() if n.tag.endswith('}g')]
    assert all(f'url(#{id})' in groups for id in ('v-fox', 'whole-fox', 'v-post'))
    raw = (frozen/'late-stop.png').read_bytes()
    assert raw[:16] == b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR'
    assert struct.unpack('>II',raw[16:24]) == (W,H)
    print(f'output: SVG has no text or external assets, SVG/PNG {W}x{H}')


def main():
    frozen = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE/'frozen'
    check_geometry()
    check_output(frozen)
    with tempfile.TemporaryDirectory(dir=HERE, prefix='.empty-rebuild-') as fresh:
        subprocess.run([sys.executable, '-B', str(HERE/'paint.py'), '--out', fresh], check=True)
        for name in ['late-stop.svg','late-stop.png']:
            new = (Path(fresh)/name).read_bytes()
            assert (frozen/name).read_bytes() == new, f'{name} did not rebuild byte-identically'
            print(f'{name}: {len(new)} bytes; SHA-256 {sha256(new).hexdigest()}')


if __name__=='__main__':
    main()
