#!/usr/bin/env python3
"""Rebuild or recover the two Before the Last Bus versions in a local document."""
import argparse
from pathlib import Path
import sys

SCRATCH = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SCRATCH / '3586-scene'))
import scene

sys.path.insert(0, str(SCRATCH / '3628-edit-versions'))
from edit_versions import ART_FILES, Document

CURB = 'at-curb'
REGION = (640, 540, 1120, 815)


def at_curb(svg):
    # Coordinates in the SVG viewBox; 68 units are about 82 PNG pixels.
    dy = 68
    shadow = '<ellipse cx="742" cy="591" rx="161" ry="17" fill="#182e36" opacity="0.48"/>'
    before, rest = svg.split(scene.FOX)
    fox, rest = rest.split(scene.POST)
    if not fox.endswith('</g></g>\n') or before.count(shadow) != 1:
        raise ValueError('unexpected fox or shadow in the published SVG')
    contact = f'<ellipse cx="742" cy="{591 + dy + 1}" rx="132" ry="9" fill="#182e36" opacity="0.48"/>'
    # Place the entire fox after the opaque post and its foot, before finishing rain.
    foot_end = next(line for line in rest.splitlines(keepends=True) if 'M660 636L686 633 705 622' in line)
    post, finishing = rest.split(foot_end)
    return (before.replace(shadow, contact) + scene.POST + post + foot_end
            + f'<g id="fox-at-curb" transform="translate(0 {dy})">\n' + fox + finishing)


def render(variant, svg, png):
    scene.render('published', svg, png)  # Verify and copy the frozen original, never rasterize v001.
    if variant == CURB:
        art = at_curb(svg.read_bytes().decode('utf-8'))
        scene._cpu_raster(art, png)
        svg.write_bytes(art.encode('utf-8'))


def show(version):
    print(f'{version.id}  {version.label}')
    for name in ART_FILES:
        print(f'{name}: {version.folder / name}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--doc', type=Path, required=True, help='your local version directory, not the repository')
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('build', help='create v001 and v002 in a new or empty document')
    commands.add_parser('history', help='list saved versions and the current pointer')
    open_command = commands.add_parser('open', help='verify and show saved art without switching')
    open_command.add_argument('version', nargs='?')
    restore = commands.add_parser('restore', help='switch to a verified saved version without deleting any')
    restore.add_argument('version')
    args = parser.parse_args()
    dest = args.doc.resolve()
    if dest.is_relative_to(SCRATCH.parent):
        parser.error('--doc must be outside the checkout; use a new directory under mktemp -d')
    doc = Document(dest, identity={'base': scene.REVISION, 'edition': 'late-stop-at-curb'},
                   edit_key='relation', variants=('published', CURB), render=render)
    try:
        if args.command == 'open':
            show(doc.open(args.version))
        elif args.command == 'restore':
            show(doc.restore(args.version))
        elif args.command == 'history':
            current, versions = doc.history()
            for v in versions:
                print(f'{"*" if v.id == current else " "} {v.id}  {v.label}')
        else:
            from PIL import Image

            if not __debug__:
                raise ValueError('run the CPU renderer without python -O')
            original = doc.init('发布原版 / Published original')
            doc.move(CURB)
            revised = doc.save('狐狸从亭外经过 / Fox passing outside the shelter')
            for v in (original, revised):
                v = doc.open(v.id)
                with Image.open(v.folder / 'art.png') as image:
                    image.crop(REGION).save(dest / f'{v.id}-detail.png')
                show(v)
                print(f'detail PNG: {dest / f"{v.id}-detail.png"}')
    except (OSError, ValueError, RuntimeError) as exc:
        parser.exit(1, f'{exc}\n')


if __name__ == '__main__':
    main()
