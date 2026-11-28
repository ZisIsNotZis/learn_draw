#!/usr/bin/env python3
"""在《叶下》里试摆主叶、预览鱼叶交界和保存版本。"""
import argparse
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

SCRATCH = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRATCH / '3586-scene' / 'pond3609'))
import adapter

sys.path.insert(0, str(SCRATCH / '3628-edit-versions'))
from edit_versions import ART_FILES, Document

BASE = 'c0170171141a0f44b139a5a2e724e40225c1a61b'
PARTS = {'main-lily': '大睡莲叶（可移动）', 'red-fish': '红鱼（固定）'}
PLACEMENTS = {'published': '大叶在发布位置', 'peek': '大叶向左上挪开'}


def show(version):
    print(f'{version.id}  {version.label}  ← {version.parent or "发布源"}')
    print(PLACEMENTS[version.edit] + '；红鱼位置不变。')
    for name in ART_FILES:
        print(f'{name}: {version.folder / name}')


def preview(doc, placement, parts):
    from PIL import Image

    published = doc.open('v001').folder / 'art.png' if placement == 'published' else None
    target = doc.folder / 'previews' / placement
    target.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix='.render-', dir=target) as temp:
        stage = Path(temp)
        if published is not None:
            full = published
        else:
            full = stage / 'art.png'
            adapter.render(placement, stage / 'art.svg', full)
        with Image.open(full) as im:
            im.crop(adapter.CROP).save(stage / 'junction.png')
        if placement != 'published':
            full = full.replace(target / 'art.png')
        cut = (stage / 'junction.png').replace(target / 'junction.png')
    print(f'所选：{" + ".join(dict.fromkeys(parts))}；{PLACEMENTS[placement]}。')
    print(f'鱼叶交界 PNG（原尺寸，裁区 {adapter.CROP}）：{cut}')
    print(f'全图 PNG：{full}')


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--doc', type=Path, required=True, metavar='DIR', help='版本与预览所在的本地目录')
    sub = p.add_subparsers(dest='command', required=True, metavar='COMMAND')
    sub.add_parser('init', help='在新目录保存发布原图 v001')
    sub.add_parser('layers', help='查找部件名、当前草稿与可移动位置')
    s = sub.add_parser('preview', help='查看所选部件之间的交界裁图和全图')
    s.add_argument('parts', choices=tuple(PARTS), nargs='+', metavar='PART')
    s = sub.add_parser('move', help='试摆大睡莲叶，只更新草稿')
    s.add_argument('part', choices=tuple(PARTS))
    s.add_argument('where', choices=('up-left', 'original'))
    s = sub.add_parser('save', help='另存草稿，不覆盖旧版')
    s.add_argument('--label', required=True, help='便于找回这版的名字')
    s = sub.add_parser('open', help='核对保存版并给出 PNG、SVG 路径；不打开未保存草稿')
    s.add_argument('version', nargs='?')
    sub.add_parser('history', help='列出全部版本、父版和当前版')
    s = sub.add_parser('restore', help='回到指定版本，不覆盖或删除任何保存版')
    s.add_argument('version')
    s.add_argument('--discard', action='store_true', help='明确丢弃未保存的试摆')
    return p


def main(argv=None):
    p = parser()
    args = p.parse_args(argv)
    try:
        doc = Document(args.doc, identity={'base': BASE, 'scene': 'pond'}, edit_key='placement',
                       variants=PLACEMENTS, render=adapter.render)
        cmd = args.command
        if cmd == 'init':
            show(doc.init('发布版《叶下》'))
        elif cmd == 'layers':
            saved, draft = doc.status()
            print(f'当前：{saved.id}；草稿：{PLACEMENTS[draft]}' + ('（未保存）' if draft != saved.edit else ''))
            for key, label in PARTS.items():
                print(f'  {key:10} {label}')
            print('可改：move main-lily up-left（试摆）或 move main-lily original（回到发布位置）。')
            print('看同一块鱼叶交界：preview main-lily red-fish。')
        elif cmd == 'preview':
            _, draft = doc.status()
            preview(doc, draft, args.parts)
        elif cmd == 'move':
            if args.part != 'main-lily':
                raise ValueError('这次只移动大睡莲叶（main-lily）；红鱼位置固定。')
            placement = {'up-left': 'peek', 'original': 'published'}[args.where]
            doc.move(placement)
            print(f'草稿：{PLACEMENTS[placement]}。运行 preview 看图，save 另存。')
        elif cmd == 'save':
            show(doc.save(args.label))
        elif cmd == 'open':
            show(doc.open(args.version))
        elif cmd == 'history':
            current, versions = doc.history()
            for version in versions:
                mark = '*' if version.id == current else ' '
                print(f'{mark} {version.id} ← {version.parent or "发布源"}：{version.label}；{PLACEMENTS[version.edit]}')
        elif cmd == 'restore':
            show(doc.restore(args.version, discard=args.discard))
    except (OSError, RuntimeError, ValueError, AssertionError) as exc:
        p.exit(1, f'编辑器：{exc}\n')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
