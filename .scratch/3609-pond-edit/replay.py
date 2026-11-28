#!/usr/bin/env python3
"""Replay the 《叶下》 editor in a new or empty output directory."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageChops

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = 'c0170171141a0f44b139a5a2e724e40225c1a61b'
CROP = (205, 125, 466, 293)


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def replay(folder):
    cmd = [sys.executable, '-B', str(HERE / 'edit.py'), '--doc', str(folder)]

    def run(*args, refusal=None, shows=None):
        print('\n$ edit.py --doc ' + str(folder) + ' ' + ' '.join(args), flush=True)
        out = subprocess.run(cmd + list(args), text=True, capture_output=True)
        print(out.stdout + out.stderr, end='')
        if refusal is None:
            out.check_returncode()
        else:
            require(out.returncode == 1 and refusal in out.stderr, f'应拒绝：{refusal}')
        if shows is not None:
            require(out.stdout.startswith(shows + '  '), f'应打开 {shows}')

    v1, v2 = (folder / 'versions' / n for n in ('v001', 'v002'))
    previews = folder / 'previews'
    parts = ('main-lily', 'red-fish')
    run('init', shows='v001')
    run('layers')
    run('preview', *parts)
    for ext in ('png', 'svg'):
        path = f'.scratch/3546-pond/evidence/artwork.{ext}'
        published = subprocess.check_output(['git', '-C', str(ROOT), 'show', f'{BASE}:{path}'])
        require((v1 / f'art.{ext}').read_bytes() == published, f'发布 {ext} 与固定提交不同')

    run('move', 'red-fish', 'up-left', refusal='红鱼位置固定')
    run('move', 'main-lily', 'up-left')
    run('restore', 'v001', refusal='有未保存的草稿')
    run('preview', *parts)
    run('save', '--label', '露一只眼', shows='v002')
    run('open', shows='v002')
    require((previews / 'peek/art.png').read_bytes() == (v2 / 'art.png').read_bytes(),
            '另存 PNG 与试摆全图不同')

    def hashes():
        return {p.relative_to(folder): sha256(p.read_bytes()).hexdigest()
                for p in folder.glob('versions/*/*') if p.is_file()}

    saved = hashes()
    require(len(saved) == 6, '应有两个版本，各含版本记录、PNG 和 SVG')
    run('restore', 'v001', shows='v001')
    run('open', shows='v001')
    run('open', 'v002', shows='v002')
    run('open', shows='v001')  # Viewing v002 did not switch which version is being edited.
    run('history')
    require(hashes() == saved, '恢复或重开改动了保存件')

    full = []
    for placement, version in (('published', v1), ('peek', v2)):
        with (Image.open(version / 'art.png') as art,
              Image.open(previews / placement / 'junction.png') as junction):
            require(art.size == (640, 460), '全图不是 640×460')
            art, junction = art.convert('RGB'), junction.convert('RGB')
            require(junction.size == (CROP[2] - CROP[0], CROP[3] - CROP[1]), '裁图尺寸不符')
            require(ImageChops.difference(art.crop(CROP), junction).getbbox() is None,
                    f'{placement} 不是保存版的同区裁图')
            full.append(art)
    bounds = ImageChops.difference(*full).getbbox()
    require(bounds is not None, '两版没有画面区别')
    for path, digest in sorted(saved.items()):
        print(f'{digest}  {path}')
    print(f'两版 PNG 的 RGB 差分框：{bounds}')
    print('通过：真实 CLI 另存、恢复、重开；发布图等于固定提交；同区裁图与全图一致。')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('doc', type=Path, help='新的或空的文档目录')
    replay(parser.parse_args().doc.resolve())
