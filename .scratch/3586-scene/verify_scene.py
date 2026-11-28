"""Exercise the scene API through CPU PNGs, without modifying the publication."""
import math
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from PIL import Image, ImageChops

from scene import FROZEN, PARTS, _cpu_raster, render


def _ordering(path: Path, is_front: bool) -> list[bytes]:
    items = list(ET.parse(path).getroot())
    fox = next(i for i, node in enumerate(items) if node.get('clip-path') == 'url(#v-fox)')
    glass = next(i for i, node in enumerate(items) if node.get('id') == 'side-glass-surface')
    post = next(i for i, node in enumerate(items) if node.get('clip-path') == 'url(#v-post)')
    assert (glass, fox) == (post - 2, post - 1) if is_front else (fox, glass) == (post - 2, post - 1)
    if not is_front:
        items[fox], items[glass] = items[glass], items[fox]
    return [ET.tostring(node) for node in items]


def _test(folder: Path) -> None:
    images: dict[str, Image.Image] = {}
    for relation in ('published', 'front', 'behind'):
        svg, png = (folder / f'{relation}.{suffix}' for suffix in ('svg', 'png'))
        render(relation, svg, png)
        with Image.open(png) as image:
            assert image.size == (1200, 840)
            images[relation] = image.convert('RGB')
    for suffix in ('svg', 'png'):
        assert (folder / f'published.{suffix}').read_bytes() == (FROZEN / f'late-stop.{suffix}').read_bytes()
    _cpu_raster((folder / 'published.svg').read_text(encoding='utf-8'), folder / 'rebuild.png')
    with Image.open(folder / 'rebuild.png') as rebuilt:
        assert ImageChops.difference(images['published'], rebuilt.convert('RGB')).getbbox() is None

    assert _ordering(folder / 'front.svg', True) == _ordering(folder / 'behind.svg', False)
    for relation in ('front', 'behind'):
        published_nodes = list(ET.parse(folder / 'published.svg').getroot())
        edited_nodes = list(ET.parse(folder / f'{relation}.svg').getroot())
        for selector in (None, 'url(#v-post)'):
            # Reuse frozen <defs> (including the depth-derived clip) and upright.
            def find(nodes):
                return nodes[0] if selector is None else next(n for n in nodes if n.get('clip-path') == selector)
            assert ET.tostring(find(edited_nodes)) == ET.tostring(find(published_nodes))

    # Check all changed pixels lie in the overlap of the public part bounds;
    # one extra pixel accounts for an anti-aliased edge of the clipped glass.
    fox, side = PARTS['fox'], PARTS['side-glass']
    intersection = tuple((max if i < 2 else min)(fox[i], side[i]) for i in range(4))
    left, top = [math.floor(n * 1.2) - 1 for n in intersection[:2]]
    right, bottom = [math.ceil(n * 1.2) + 1 for n in intersection[2:]]
    diff = ImageChops.difference(images['front'], images['behind'])
    box = diff.getbbox()
    assert box is not None and left <= box[0] < box[2] <= right and top <= box[1] < box[3] <= bottom
    print(f'Front/behind difference in PNG pixels: {box} (all within fox–pane overlap)')

    # Reflection witness: inside the shared silhouette and along its pale line.
    crossing = (916, 637)
    assert images['front'].getpixel(crossing) == images['published'].getpixel(crossing)
    assert images['behind'].getpixel(crossing)[1] > images['front'].getpixel(crossing)[1] + 25
    print('Published bytes, CPU rebuild pixels, unchanged post, and reversible glass order verified.')


if __name__ == '__main__':
    with TemporaryDirectory() as temp:
        _test(Path(temp))
