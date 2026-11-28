#!/usr/bin/env python3
"""Replay the public editor from scratch and leave both versions openable."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageChops

HERE = Path(__file__).resolve().parent


def replay(folder):
    command = [sys.executable, '-B', str(HERE / 'edit.py'), '--doc', str(folder)]

    def run(*args, fails_with=None):
        print('\n$ edit.py ' + ' '.join(args), flush=True)
        result = subprocess.run(command + list(args), text=True, capture_output=True)
        print(result.stdout + result.stderr, end='')
        if fails_with is None:
            result.check_returncode()
        elif result.returncode != 1 or fails_with not in result.stderr:
            raise RuntimeError(f'预期命令会拒绝：{fails_with}')

    def require(ok, message):
        if not ok:
            raise RuntimeError(message)

    def pixels(path):
        with Image.open(path) as im:
            require(im.size == (1200, 840), f'{path} 不是 1200×840')
            return im.convert('RGB')

    def hashes():
        return {p.relative_to(folder): sha256(p.read_bytes()).hexdigest()
                for p in folder.glob('versions/*/art.*')}

    v1, v2 = (folder / 'versions' / n for n in ('v001', 'v002'))
    previews = folder / 'previews'
    run('init')
    run('layers')
    run('preview', 'fox', 'side-glass', 'post')
    for suffix in ('svg', 'png'):
        published = HERE.parent / '3567-creator' / 'frozen' / f'late-stop.{suffix}'
        require((v1 / f'art.{suffix}').read_bytes() == published.read_bytes(),
                '发布版字节不一致')
    run('move', 'fox', 'front', 'post', fails_with='这个切片只开放')
    run('move', 'fox', 'front', 'side-glass')
    run('preview', 'fox', 'side-glass', 'post')
    run('save', '--label', '狐狸在挡板前')
    run('open')
    require((previews / 'front/art.png').read_bytes() == (v2 / 'art.png').read_bytes(),
            '同次重跑中，正向全图预览与保存的 PNG 不一致')
    saved = hashes()
    require(len(saved) == 4, '应有两个版本，各有 PNG 和 SVG')

    run('move', 'fox', 'behind', 'side-glass')
    run('preview', 'fox', 'side-glass', 'post')
    run('restore', 'v001', fails_with='有未保存的草稿')
    run('restore', 'v001', '--discard')
    run('open')
    run('open', 'v002')
    run('history')
    require(hashes() == saved, '恢复后保存件改变了')

    before, front, behind = map(pixels, (v1 / 'art.png', v2 / 'art.png', previews / 'behind/art.png'))
    before_front = ImageChops.difference(before, front).getbbox()
    front_behind = ImageChops.difference(front, behind).getbbox()
    require(before_front is not None, '正向编辑没有改变发布图')
    require(front_behind is not None, '两个关系没有画面区别')
    print(f'发布版→正向差分框：{before_front}；正向→反向差分框：{front_behind}')
    for path, digest in sorted(saved.items()):
        print(f'{digest}  {folder / path}')
    print('通过：从空目录重跑 CLI；恢复发布版后，两张保存图和 SVG 均保留原字节。')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('doc', type=Path, help='新的或空的本地输出目录')
    replay(parser.parse_args().doc.resolve())
