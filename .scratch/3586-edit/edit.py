#!/usr/bin/env python3
"""在《末班以前》里选部件、预览、调整遮挡关系和保存版本。"""
import argparse
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
# The one scene adapter is private to the editor; edit commands are the user API.
sys.path.insert(0, str(HERE.parent / '3586-scene'))
import scene

sys.path.insert(0, str(HERE.parent / '3628-edit-versions'))
from edit_versions import ART_FILES, Document

NAMES = {'fox': '狐狸', 'side-glass': '右侧透明挡板', 'post': '不透明立柱'}
RELATIONS = {'published': '发布原样（未指定新的狐狸／挡板关系）',
             'front': '狐狸在透明挡板前', 'behind': '狐狸在透明挡板后'}
BASE = '3c1d307041ec752f0a21675717ba6d3118bab073'
RELATION = 'fox / side-glass'
FIXED = 'post 在 fox 前（固定，保持原遮挡）'


def render(relation, svg, png):
    if relation != 'published' and not __debug__:
        raise RuntimeError('请不要用 python -O 运行 CPU 渲染。')
    scene.render(relation, svg, png)


def show(version):
    print(f'{version.id}  {version.label}  ← {version.parent or "发布源"}')
    print(RELATIONS[version.edit] + '；' + FIXED)
    for name in ART_FILES:
        print(f'{name}: {version.folder / name}')


def preview(doc, relation, parts):
    from PIL import Image

    # Every preview is an actual render. Native-scale crop, no labels or overlay.
    rendered = doc.folder / 'previews' / relation
    png = doc.open('v001').folder / 'art.png' if relation == 'published' else None
    rendered.mkdir(parents=True, exist_ok=True)
    if png is None:
        with tempfile.TemporaryDirectory(prefix='.render-', dir=rendered) as stage:
            raster = Path(stage) / 'art.png'
            render(relation, Path(stage) / 'art.svg', raster)
            png = rendered / 'art.png'
            raster.replace(png)
    boxes = [scene.PARTS[p] for p in parts]
    x0, y0 = min(b[0] for b in boxes), min(b[1] for b in boxes)
    x1, y1 = max(b[2] for b in boxes), max(b[3] for b in boxes)
    if 'fox' in parts:
        _, y0, _, y1 = scene.PARTS['fox']  # Focus on the contact region across the selection.
    with Image.open(png) as im:
        w, h = im.size
        crop = (max(0, (x0 - 10) * w // 1000), max(0, (y0 - 10) * h // 700),
                min(w, ((x1 + 10) * w + 999) // 1000), min(h, ((y1 + 10) * h + 699) // 700))
        output = rendered / ('+'.join(parts) + '.png')
        im.crop(crop).save(output)
    print(f'部件：{" + ".join(parts)}；{RELATIONS[relation]}')
    print(f'局部 PNG（原尺寸，裁区 {crop}）：{output}')
    print(f'全图 PNG：{png}')


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--doc', type=Path, required=True, metavar='DIR', help='版本与预览保存在这个本地文档目录')
    sub = p.add_subparsers(dest='command', required=True, metavar='COMMAND')
    sub.add_parser('init', help='新建文档，保存原始发布版 v001')
    sub.add_parser('layers', help='列出可选部件、当前草稿与可修改的关系')
    s = sub.add_parser('preview', help='把所选部件所在区域渲染成原尺寸 PNG')
    s.add_argument('parts', choices=tuple(NAMES), nargs='+', metavar='PART')
    s = sub.add_parser('move', help='改变一个部件相对于另一个部件的前后位置（只改草稿）')
    s.add_argument('part', choices=tuple(NAMES))
    s.add_argument('where', choices=('front', 'behind'))
    s.add_argument('anchor', choices=tuple(NAMES))
    s = sub.add_parser('save', help='把草稿存成新版本，不覆盖旧版')
    s.add_argument('--label', required=True, help='给这个版本起一个便于找回的名字')
    s = sub.add_parser('open', help='核对已保存的文件，然后给出可打开的 PNG 和 SVG 路径')
    s.add_argument('version', nargs='?', help='不填则使用当前版本（不是未保存草稿）')
    sub.add_parser('history', help='列出版本、父版本和当前所在版本')
    s = sub.add_parser('restore', help='回到指定版本继续编辑，不覆盖以后的版本')
    s.add_argument('version')
    s.add_argument('--discard', action='store_true', help='明确丢弃未保存的关系变动')
    return p


def main(argv=None):
    p = parser()
    args = p.parse_args(argv)
    try:
        doc = Document(args.doc, identity={'base': BASE}, edit_key='relation',
                       variants=RELATIONS, render=render)
        cmd = args.command
        if cmd == 'init':
            show(doc.init('发布版《末班以前》'))
        elif cmd == 'layers':
            saved, draft = doc.status()
            print(f'当前：{saved.id}；草稿：{RELATIONS[draft]}' + ('（未保存）' if draft != saved.edit else ''))
            for key, label in NAMES.items():
                print(f'  {key:12} {label}')
            print(f'可改：{RELATION}（move fox front|behind side-glass）。{FIXED}。')
            print('选部件看局部：preview PART [PART ...]；含 fox 时对准与狐狸相接的区域。')
        elif cmd == 'preview':
            _, draft = doc.status()
            preview(doc, draft, list(dict.fromkeys(args.parts)))
        elif cmd == 'move':
            if (args.part, args.anchor) != ('fox', 'side-glass'):
                raise ValueError(f'这个切片只开放 {RELATION}。{FIXED}。')
            doc.move(args.where)
            print(f'草稿：{RELATIONS[args.where]}；{FIXED}。运行 preview 看图，save 保存。')
        elif cmd == 'save':
            show(doc.save(args.label))
        elif cmd == 'open':
            show(doc.open(args.version))
        elif cmd == 'history':
            current, versions = doc.history()
            for version in versions:
                mark = '*' if version.id == current else ' '
                print(f'{mark} {version.id} ← {version.parent or "发布源"}：{version.label}；{RELATIONS[version.edit]}')
        elif cmd == 'restore':
            show(doc.restore(args.version, discard=args.discard))
    except (OSError, RuntimeError, ValueError, AssertionError) as exc:
        p.exit(1, f'编辑器：{exc}\n')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
