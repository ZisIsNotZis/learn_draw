"""Private version storage for the two local painting editors.

Scenes supply their existing record identity, edit values, and PNG/SVG renderer.
The CLI owns what can be moved, previews, and presentation. No record migration.
"""
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import re
from tempfile import NamedTemporaryFile, TemporaryDirectory

ART_FILES = ('art.png', 'art.svg')
_VERSION_ID = re.compile(r'v[0-9]{3,}')
_DIGEST = re.compile(r'[0-9a-f]{64}')


def _valid_id(value):
    return isinstance(value, str) and _VERSION_ID.fullmatch(value) is not None


def _valid_label(label):
    if not isinstance(label, str) or not label.strip():
        return False
    try:
        label.encode('utf-8')
    except UnicodeEncodeError:
        return False
    return True


def _read_record(path):
    try:
        record = json.loads(path.read_text(encoding='utf-8'))
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f'{path} 不是有效记录。') from exc
    if not isinstance(record, dict):
        raise ValueError(f'{path} 不是有效记录。')
    return record


def _write_record(path, record):
    with NamedTemporaryFile(dir=path.parent, prefix='.' + path.name, delete=False) as out:
        temp = Path(out.name)
    try:
        temp.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def _digest(path):
    return sha256(path.read_bytes()).hexdigest()


@dataclass(frozen=True)
class Version:
    id: str
    folder: Path
    label: str
    parent: str | None
    edit: str


class Document:
    def __init__(self, folder, *, identity, edit_key, variants, render):
        self.folder = folder.resolve()
        self._state_file = self.folder / 'document.json'
        self._versions = self.folder / 'versions'
        self._identity = dict(identity)
        self._edit_key = edit_key
        self._variants = frozenset(variants)
        self._render = render  # (edit, svg_path, png_path), writes both files

    def _matches_identity(self, record):
        return all(record.get(key) == value for key, value in self._identity.items())

    def _valid_edit(self, edit):
        return isinstance(edit, str) and edit in self._variants

    def _state(self):
        if not self._state_file.is_file():
            raise ValueError('这不是编辑文档，请先运行 init。')
        record = _read_record(self._state_file)
        current, draft = record.get('current'), record.get('draft')
        if not (self._matches_identity(record) and _valid_id(current) and self._valid_edit(draft)):
            raise ValueError('document.json 不是此画的有效编辑记录。')
        return current, draft

    def _update(self, current, draft):
        _write_record(self._state_file, {**self._identity, 'current': current, 'draft': draft})

    def _load(self, version, *, verify_art=False):
        if not _valid_id(version):
            raise ValueError('版本号写作 v001、v002 …')
        folder = self._versions / version
        path = folder / 'version.json'
        if not path.is_file():
            raise ValueError(f'找不到版本 {version} 的 version.json。')
        record = _read_record(path)
        edit, label = record.get(self._edit_key), record.get('label')
        parent, sums = record.get('parent'), record.get('sha256')
        parent_ok = ('parent' in record and parent is None if version == 'v001'
                     else _valid_id(parent) and 0 < int(parent[1:]) < int(version[1:]))
        if not (self._matches_identity(record) and record.get('version') == version
                and self._valid_edit(edit) and _valid_label(label)
                and parent_ok and isinstance(sums, dict)):
            raise ValueError(f'{version} 的 version.json 不是有效版本记录。')
        for name in ART_FILES:
            expected = sums.get(name)
            if not isinstance(expected, str) or not _DIGEST.fullmatch(expected):
                raise ValueError(f'{version} 的 {name} 缺少有效的 SHA-256 记录。')
            if verify_art:
                art = folder / name
                if not art.is_file() or _digest(art) != expected:
                    raise ValueError(f'{version} 的 {name} 缺失或已更改；未修改文档。')
        return Version(version, folder, label, parent, edit)

    def _ids(self):
        return sorted((p.name for p in self._versions.iterdir() if _valid_id(p.name)),
                      key=lambda v: (int(v[1:]), v))

    def _store(self, edit, label, parent):
        number = max((int(v[1:]) for v in self._ids()), default=0) + 1
        version = f'v{number:03d}'
        target = self._versions / version
        with TemporaryDirectory(prefix='.render-', dir=self._versions) as temp:
            stage = Path(temp) / 'version'
            stage.mkdir()
            self._render(edit, stage / 'art.svg', stage / 'art.png')
            _write_record(stage / 'version.json', {
                'version': version, 'label': label, 'parent': parent, **self._identity,
                self._edit_key: edit, 'sha256': {name: _digest(stage / name) for name in ART_FILES},
            })
            stage.rename(target)
            try:
                self._update(version, edit)
            except OSError:
                # Do not leave a published version after a failed pointer update.
                target.rename(stage)
                raise
        return Version(version, target, label, parent, edit)

    def init(self, label):
        if self.folder.exists() and (not self.folder.is_dir() or any(self.folder.iterdir())):
            raise ValueError('init 需要一个新的或空的目录，不会覆盖已有文件。')
        self._versions.mkdir(parents=True)
        try:
            return self._store('published', label, None)
        except (OSError, ValueError, RuntimeError, AssertionError):
            if not any(self._versions.iterdir()):
                self._versions.rmdir()
            raise

    def status(self):
        """Current saved metadata and draft edit; no artwork read."""
        current, draft = self._state()
        return self._load(current), draft

    def move(self, edit):
        if not self._valid_edit(edit):
            raise ValueError('无效的草稿位置。')
        saved, _ = self.status()
        self._update(saved.id, edit)

    def open(self, version=None):
        current, _ = self._state()
        return self._load(current if version is None else version, verify_art=True)

    def save(self, label):
        current, draft = self._state()
        saved = self._load(current, verify_art=True)
        if draft == saved.edit:
            raise ValueError('没有未保存的改动。')
        if not _valid_label(label):
            raise ValueError('版本名不能为空，且必须能写成 UTF-8。')
        return self._store(draft, label.strip(), saved.id)

    def restore(self, version, *, discard=False):
        saved, draft = self.status()
        if draft != saved.edit and not discard:
            raise ValueError('有未保存的草稿；先保存，或加 --discard 明确丢弃。')
        target = self._load(version, verify_art=True)
        self._update(target.id, target.edit)
        return target

    def history(self):
        current, _ = self._state()
        records = [self._load(version) for version in self._ids()]
        if not any(record.id == current for record in records):
            raise ValueError(f'找不到当前版本 {current} 的 version.json。')
        return current, records
