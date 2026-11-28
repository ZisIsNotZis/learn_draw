#!/usr/bin/env python3
"""Black-box replay of both edit.py CLIs. All writes are temporary under this file."""
import argparse
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parents[1]  # HERE = .scratch/3586-new-reader/edit3628
ROOT = SCRATCH.parent
ART = ('art.png', 'art.svg')


@dataclass(frozen=True)
class Scene:
    editor: str
    field: str
    edit: str
    move: tuple[str, ...]
    undo_move: tuple[str, ...]
    preview: tuple[str, ...]
    fixed: tuple[str, ...]

    @property
    def demo(self):
        return SCRATCH / self.editor / 'demo'

    def published(self, name):
        ext = Path(name).suffix
        if self.field == 'relation':
            return (SCRATCH / '3567-creator' / 'frozen' / f'late-stop{ext}').read_bytes()
        frozen = 'c0170171141a0f44b139a5a2e724e40225c1a61b:.scratch/3546-pond/evidence/artwork'
        return subprocess.check_output(['git', 'show', frozen + ext], cwd=ROOT)


SCENES = (
    Scene('3586-edit', 'relation', 'front', ('fox', 'front', 'side-glass'),
          ('fox', 'behind', 'side-glass'), ('fox', 'side-glass', 'post'),
          ('move', 'fox', 'front', 'post')),
    Scene('3609-pond-edit', 'placement', 'peek', ('main-lily', 'up-left'),
          ('main-lily', 'original'), ('main-lily', 'red-fish'),
          ('move', 'red-fish', 'up-left')),
)


def check(condition, details):
    if not condition:
        raise AssertionError(details)


def version_file(doc, version, name='version.json'):
    return doc / 'versions' / version / name


def record(path):
    return json.loads(path.read_text(encoding='utf-8'))


def change(path, **fields):
    path.write_text(json.dumps(record(path) | fields), encoding='utf-8')


def snapshot(doc):
    return {path.relative_to(doc): path.read_bytes() if path.is_file() else None
            for path in doc.rglob('*')}


def unchanged(original, doc, *, allow_new=False):
    current = snapshot(doc)
    check(all(path in current and current[path] == value for path, value in original.items()),
          f'保存件字节（或目录）改变：{doc}')
    if not allow_new:
        check(original.keys() == current.keys(), f'失败操作创建额外文件或目录：{doc}')


def run(scene, doc, *args, shows=None, refusal=None):
    command = [sys.executable, '-B', str(SCRATCH / scene.editor / 'edit.py'), '--doc', str(doc), *args]
    before = snapshot(doc) if refusal else None
    out = subprocess.run(command, cwd=ROOT, capture_output=True, encoding='utf-8', timeout=30)
    details = f'{" ".join(args)}: exit={out.returncode}\n{out.stdout}{out.stderr}'.rstrip()
    if refusal:
        try:
            unchanged(before, doc)
        except AssertionError as exc:
            raise AssertionError(f'{exc}; {details}') from exc
        check(out.returncode == 1 and refusal in out.stderr, details)
        check('Traceback' not in out.stderr, details)
    else:
        check(out.returncode == 0 and not out.stderr, details)
    if shows:
        check(out.stdout.startswith(shows + '  '), details)
        for name in ART:
            check(f'{name}: {version_file(doc, shows, name)}' in out.stdout, details)
    return out.stdout


def check_version(scene, doc, v, mode, parent, label=None):
    meta = record(version_file(doc, v))
    expected = {'version', 'label', 'parent', 'base', scene.field, 'sha256'}
    if scene.field == 'placement':
        expected.add('scene')
        check(meta['scene'] == 'pond', meta)
    check(set(meta) == expected, f'{v} schema changed: {meta}')
    check(meta['version'] == v and meta[scene.field] == mode and meta['parent'] == parent, meta)
    check(meta['base'] == record(scene.demo / 'document.json')['base'], meta)
    if label is not None:
        check(meta['label'] == label, meta)
    for name in ART:
        path = version_file(doc, v, name)
        digest = sha256(path.read_bytes()).hexdigest()
        check(digest == meta['sha256'][name], f'{v} {name}: digest mismatch')
        print(f'  {v}/{name} {digest}', flush=True)


def check_state(scene, doc, current, draft):
    expect = dict(record(scene.demo / 'document.json'), current=current, draft=draft)
    check(record(doc / 'document.json') == expect, f'{doc} document.json changed schema/state')


def branch(scene, doc):
    old = snapshot(doc / 'versions')
    check_state(scene, doc, 'v001', 'published')
    run(scene, doc, 'open', shows='v001')
    state_before = (doc / 'document.json').read_bytes()
    run(scene, doc, 'open', 'v002', shows='v002')
    check((doc / 'document.json').read_bytes() == state_before, 'explicit open switched current or rewrote state')
    run(scene, doc, 'restore', 'v002', shows='v002')
    run(scene, doc, 'move', *scene.undo_move)
    run(scene, doc, 'restore', 'v001', refusal='有未保存的草稿')
    run(scene, doc, 'restore', 'v001', '--discard', shows='v001')
    check_state(scene, doc, 'v001', 'published')
    run(scene, doc, 'save', '--label', '不得另存干净草稿', refusal='没有未保存的')
    run(scene, doc, 'move', *scene.move)
    run(scene, doc, 'save', '--label', '从发布版分支', shows='v003')
    check_state(scene, doc, 'v003', scene.edit)
    run(scene, doc, 'open', shows='v003')
    run(scene, doc, 'restore', 'v001', shows='v001')
    history = run(scene, doc, 'history')
    for needle in ('* v001 ←', 'v002 ← v001', 'v003 ← v001'):
        check(needle in history, history)
    run(scene, doc, 'open', 'v003', shows='v003')
    check_state(scene, doc, 'v001', 'published')
    check_version(scene, doc, 'v003', scene.edit, 'v001', '从发布版分支')
    unchanged(old, doc / 'versions', allow_new=True)


def blank(scene, doc):
    doc.mkdir()
    run(scene, doc, 'init', shows='v001')
    run(scene, doc, 'init', refusal='新的或空的')
    layers = run(scene, doc, 'layers')
    check('v001' in layers and all(part in layers for part in scene.preview), layers)
    check_version(scene, doc, 'v001', 'published', None)
    for name in ART:
        check(version_file(doc, 'v001', name).read_bytes() == scene.published(name),
              f'v001 {name} differs from published source')
    run(scene, doc, 'preview', *scene.preview)
    run(scene, doc, *scene.fixed, refusal='编辑器：')
    run(scene, doc, 'move', *scene.move)
    preview = run(scene, doc, 'preview', *scene.preview)
    full = doc / 'previews' / scene.edit / 'art.png'
    check(f'全图 PNG：{full}' in preview and full.is_file(), preview)
    run(scene, doc, 'save', '--label', '试摆另存', shows='v002')
    check_version(scene, doc, 'v002', scene.edit, 'v001', '试摆另存')
    check(full.read_bytes() == version_file(doc, 'v002', 'art.png').read_bytes(), 'preview PNG differs from saved PNG')
    for name in ART:
        check(version_file(doc, 'v002', name).read_bytes() == version_file(scene.demo, 'v002', name).read_bytes(),
              f'v002 {name} differs from old demo on this CPU environment')
    run(scene, doc, 'restore', 'v001', shows='v001')
    branch(scene, doc)


def faults(scene, doc, case):
    current = doc / 'document.json'
    v1 = version_file(doc, 'v001')
    v2 = version_file(doc, 'v002')
    refuse = '编辑器：'
    if case == 'malformed document':
        current.write_text('{bad json', encoding='utf-8')
        run(scene, doc, 'open', 'v002', refusal=refuse)
    elif case == 'invalid current id':
        change(current, current=['v001'])
        run(scene, doc, 'open', 'v002', refusal=refuse)
    elif case == 'invalid draft type':
        change(current, draft=['published'])
        run(scene, doc, 'move', *scene.move, refusal=refuse)
    elif case == 'current metadata is not selected by explicit open':
        v1.write_text('[]', encoding='utf-8')
        run(scene, doc, 'open', 'v002', shows='v002')
        run(scene, doc, 'open', refusal=refuse)
        run(scene, doc, 'restore', 'v002', '--discard', refusal=refuse)
        run(scene, doc, 'save', '--label', '不得写入', refusal=refuse)
    elif case == 'wrong chosen metadata identity':
        change(v2, version='v001')
        run(scene, doc, 'open', 'v002', refusal=refuse)
        run(scene, doc, 'restore', 'v002', '--discard', refusal=refuse)
    elif case == 'invalid chosen label':
        change(v2, label=['bad'])
        run(scene, doc, 'open', 'v002', refusal=refuse)
        run(scene, doc, 'history', refusal=refuse)
    elif case == 'invalid chosen parent':
        change(v2, parent={'bad': 'v001'})
        run(scene, doc, 'restore', 'v002', '--discard', refusal=refuse)
    elif case == 'invalid digest map':
        change(v2, sha256=None)
        run(scene, doc, 'open', 'v002', refusal=refuse)
        run(scene, doc, 'restore', 'v002', '--discard', refusal=refuse)
    elif case == 'restore checks digest metadata even for current':
        change(v1, sha256={'art.svg': 'not-a-digest'})
        run(scene, doc, 'open', 'v002', shows='v002')
        run(scene, doc, 'restore', 'v002', '--discard', refusal=refuse)
    elif case == 'target svg missing':
        version_file(doc, 'v002', 'art.svg').unlink()
        run(scene, doc, 'open', shows='v001')
        run(scene, doc, 'open', 'v002', refusal='art.svg')
        run(scene, doc, 'restore', 'v002', '--discard', refusal='art.svg')
    elif case == 'current png damaged; restore recovers':
        run(scene, doc, 'move', *scene.move)
        damaged = version_file(doc, 'v001', 'art.png')
        damaged.write_bytes(damaged.read_bytes() + b'tampered')
        old = snapshot(doc / 'versions')
        run(scene, doc, 'open', refusal='art.png')
        run(scene, doc, 'open', 'v002', shows='v002')
        run(scene, doc, 'save', '--label', '不得从损坏版本保存', refusal='art.png')
        run(scene, doc, 'restore', 'v002', refusal='有未保存的草稿')
        run(scene, doc, 'restore', 'v002', '--discard', shows='v002')
        run(scene, doc, 'open', shows='v002')
        run(scene, doc, 'restore', 'v001', refusal='art.png')
        check_state(scene, doc, 'v002', scene.edit)
        unchanged(old, doc / 'versions')
    else:
        raise AssertionError(case)


CASES = (
    'malformed document', 'invalid current id', 'invalid draft type',
    'current metadata is not selected by explicit open', 'wrong chosen metadata identity',
    'invalid chosen label', 'invalid chosen parent', 'invalid digest map',
    'restore checks digest metadata even for current', 'target svg missing',
    'current png damaged; restore recovers',
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scene', choices=[scene.editor for scene in SCENES])
    args = parser.parse_args()
    scenes = [scene for scene in SCENES if args.scene is None or scene.editor == args.scene]
    total = passed = 0
    with TemporaryDirectory(dir=HERE, prefix='accept-') as temp:
        for scene in scenes:
            official = snapshot(scene.demo)
            cases = [('copy old demo and branch', True, lambda doc: branch(scene, doc)),
                     ('init blank and branch', False, lambda doc: blank(scene, doc))]
            cases.extend((case, True, lambda doc, case=case: faults(scene, doc, case)) for case in CASES)
            for i, (case, copy_demo, test) in enumerate(cases):
                total += 1
                doc = Path(temp) / f'{scene.editor}-{i}'
                if copy_demo:
                    shutil.copytree(scene.demo, doc)
                try:
                    test(doc)
                except (AssertionError, KeyError, OSError, subprocess.SubprocessError) as exc:
                    print(f'FAIL {scene.editor} / {case}: {exc}', flush=True)
                else:
                    passed += 1
                    print(f'PASS {scene.editor} / {case}', flush=True)
            unchanged(official, scene.demo)
    print(f'{passed}/{total} scenarios passed', flush=True)
    return int(passed != total)


if __name__ == '__main__':
    raise SystemExit(main())
