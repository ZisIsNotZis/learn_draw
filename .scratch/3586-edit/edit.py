#!/usr/bin/env python3
"""在《末班以前》里选部件、预览、调整遮挡关系和保存版本。"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
import tempfile

HERE = Path(__file__).resolve().parent
# The one scene adapter is private to the editor; edit commands are the user API.
sys.path.insert(0, str(HERE.parent / '3586-scene'))
import scene

NAMES = {'fox': '狐狸', 'side-glass': '右侧透明挡板', 'post': '不透明立柱'}
RELATIONS = {'published': '发布原样（未指定新的狐狸／挡板关系）',
             'front': '狐狸在透明挡板前', 'behind': '狐狸在透明挡板后'}
BASE = '3c1d307041ec752f0a21675717ba6d3118bab073'
RELATION = 'fox / side-glass'
FIXED = 'post 在 fox 前（固定，保持原遮挡）'


def write_json(path, data):
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent,
                                     prefix='.' + path.name, delete=False) as out:
        tmp = Path(out.name)
        json.dump(data, out, ensure_ascii=False, indent=2)
        out.write('\n')
    try:
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


class Document:
    def __init__(self, folder):
        self.folder = folder.resolve()
        self.state_file = self.folder / 'document.json'
        self.versions = self.folder / 'versions'

    def state(self):
        if not self.state_file.is_file():
            raise ValueError('这不是编辑文档，请先运行 init。')
        state = read_json(self.state_file)
        if state.get('base') != BASE or state.get('draft') not in RELATIONS:
            raise ValueError('不是此发布版的有效编辑文档。')
        return state

    def update(self, current, draft):
        write_json(self.state_file, {'base': BASE, 'current': current, 'draft': draft})

    def version_dir(self, version):
        if not isinstance(version, str) or not re.fullmatch(r'v[0-9]{3,}', version):
            raise ValueError('版本号写作 v001、v002 …')
        folder = self.versions / version
        if not (folder / 'version.json').is_file():
            raise ValueError(f'找不到版本 {version}。')
        return folder

    def version(self, version):
        folder = self.version_dir(version)
        meta = read_json(folder / 'version.json')
        if (meta.get('version') != version or meta.get('base') != BASE
                or meta.get('relation') not in RELATIONS):
            raise ValueError(f'{version} 不是有效版本。')
        return folder, meta

    def ids(self):
        return sorted((p.name for p in self.versions.iterdir()
                       if p.is_dir() and re.fullmatch(r'v[0-9]{3,}', p.name)),
                      key=lambda v: int(v[1:]))

    def store(self, relation, label, parent):
        version = f'v{max((int(v[1:]) for v in self.ids()), default=0) + 1:03d}'
        target = self.versions / version
        with tempfile.TemporaryDirectory(prefix='.render-', dir=self.versions) as stage:
            rendered = Path(stage) / 'version'
            rendered.mkdir()
            paths = render(relation, rendered)
            write_json(rendered / 'version.json', {
                'version': version, 'label': label, 'parent': parent, 'base': BASE,
                'relation': relation, 'sha256': {p.name: digest(p) for p in paths},
            })
            rendered.rename(target)
        self.update(version, relation)
        return version

    def existing(self, version):
        folder, meta = self.version(version)
        for name in ('art.svg', 'art.png'):
            path = folder / name
            if not path.is_file() or digest(path) != meta['sha256'].get(name):
                raise ValueError(f'{version} 的 {name} 缺失或已更改；未修改文档。')
        return folder, meta


def render(relation, folder):
    if relation != 'published' and not __debug__:
        raise RuntimeError('请不要用 python -O 运行 CPU 渲染。')
    svg, png = folder / 'art.svg', folder / 'art.png'
    scene.render(relation, svg, png)
    return svg, png


def show(doc, version):
    folder, meta = doc.existing(version)
    print(f'{version}  {meta["label"]}  ← {meta["parent"] or "发布源"}')
    print(RELATIONS[meta['relation']] + '；' + FIXED)
    for name in ('art.png', 'art.svg'):
        print(f'{name}: {folder / name}')


def preview(doc, relation, parts):
    from PIL import Image

    # Every preview is an actual render. Native-scale crop, no labels or overlay.
    rendered = doc.folder / 'previews' / relation
    rendered.mkdir(parents=True, exist_ok=True)
    if relation == 'published':
        frozen, _ = doc.existing('v001')
        png = frozen / 'art.png'
    else:
        with tempfile.TemporaryDirectory(prefix='.render-', dir=rendered) as stage:
            _, raster = render(relation, Path(stage))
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
    doc = Document(args.doc)
    try:
        cmd = args.command
        if cmd == 'init':
            # Don't reuse a folder with unrelated files or an existing document.
            if doc.folder.exists() and (not doc.folder.is_dir() or any(doc.folder.iterdir())):
                raise ValueError('init 需要一个新的或空的目录，不会覆盖已有文件。')
            doc.versions.mkdir(parents=True)
            show(doc, doc.store('published', '发布版《末班以前》', None))
            return 0
        state = doc.state()
        current, draft = state['current'], state['draft']
        if cmd == 'layers':
            _, saved = doc.version(current)
            print(f'当前：{current}；草稿：{RELATIONS[draft]}' + ('（未保存）' if draft != saved['relation'] else ''))
            for key, label in NAMES.items():
                print(f'  {key:12} {label}')
            print(f'可改：{RELATION}（move fox front|behind side-glass）。{FIXED}。')
            print('选部件看局部：preview PART [PART ...]；含 fox 时对准与狐狸相接的区域。')
        elif cmd == 'preview':
            preview(doc, draft, list(dict.fromkeys(args.parts)))
        elif cmd == 'move':
            if (args.part, args.anchor) != ('fox', 'side-glass'):
                raise ValueError(f'这个切片只开放 {RELATION}。{FIXED}。')
            doc.update(current, args.where)
            print(f'草稿：{RELATIONS[args.where]}；{FIXED}。运行 preview 看图，save 保存。')
        elif cmd == 'save':
            _, saved = doc.existing(current)
            if draft == saved['relation']:
                raise ValueError('没有未保存的关系变动。')
            if not args.label.strip():
                raise ValueError('版本名不能为空。')
            show(doc, doc.store(draft, args.label.strip(), current))
        elif cmd == 'open':
            show(doc, args.version or current)
        elif cmd == 'history':
            for version in doc.ids():
                _, meta = doc.version(version)
                mark = '*' if version == current else ' '
                print(f'{mark} {version} ← {meta["parent"] or "发布源"}：{meta["label"]}；{RELATIONS[meta["relation"]]}')
        elif cmd == 'restore':
            _, saved = doc.version(current)
            if draft != saved['relation'] and not args.discard:
                raise ValueError('有未保存的草稿；先保存，或加 --discard 明确丢弃。')
            _, meta = doc.existing(args.version)
            doc.update(args.version, meta['relation'])
            show(doc, args.version)
    except (OSError, RuntimeError, ValueError, AssertionError) as exc:
        p.exit(1, f'编辑器：{exc}\n')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
