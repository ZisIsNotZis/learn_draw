#!/usr/bin/env python3
"""Rebuild the two shore paintings and open or restore either saved version."""
import argparse
from pathlib import Path
import sys

import scene

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / '3628-edit-versions'))
from edit_versions import ART_FILES, Document

BASE = '0be6b8afc37d916343b8b366b7d43e08684518af'
# The existing Document.init calls the first state "published". This is its
# storage name, not a claim that the shore painting was previously published.
SCENE_STATES = {'published': 'original', 'edited': 'edited'}


def render(variant, svg, png):
    scene.render(SCENE_STATES[variant], svg, png)


def show(version):
    print(f'{version.id}  {version.label}')
    for name in ART_FILES:
        print(f'{name}: {version.folder / name}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--doc', type=Path, required=True, help='version directory outside the checkout')
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('build', help='render the original and revision into a new or empty document')
    commands.add_parser('history', help='list both versions and mark the current one')
    commands.add_parser('open', help='verify a version without switching').add_argument('version', nargs='?')
    commands.add_parser('restore', help='switch to a verified version').add_argument('version')
    args = parser.parse_args()
    dest = args.doc.resolve()
    if dest.is_relative_to(HERE.parents[1]):
        parser.error('--doc must be outside the checkout')
    if not __debug__:
        parser.error('run without python -O')
    doc = Document(dest, identity={'base': BASE, 'edition': '3708-at-the-shore'},
                   edit_key='pose', variants=SCENE_STATES, render=render)
    try:
        if args.command == 'build':
            show(doc.init('初到水边 / At the waterline'))
            doc.move('edited')
            show(doc.save('龟身跨过水线 / Across the waterline'))
        elif args.command == 'history':
            current, versions = doc.history()
            for version in versions:
                print(f'{"*" if version.id == current else " "} {version.id}  {version.label}')
        elif args.command == 'open':
            show(doc.open(args.version))
        else:
            show(doc.restore(args.version))
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
