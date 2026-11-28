"""Deterministic local fault tests; the separate acceptance replay uses both real CLIs."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from edit_versions import Document


class WriteFailures(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.fail_render = False
        self.doc = Document(self.root, identity={'base': 'fixture'}, edit_key='relation',
                            variants=('published', 'edited'), render=self.render)

    def render(self, edit, svg, png):
        svg.write_bytes(f'SVG: {edit}'.encode())
        if self.fail_render:
            raise RuntimeError('test: render stopped after SVG')
        png.write_bytes(f'PNG: {edit}'.encode())

    def snapshot(self):
        return {p.relative_to(self.root): p.read_bytes() if p.is_file() else None
                for p in self.root.rglob('*')}

    def test_failed_init_can_be_retried(self):
        self.fail_render = True
        with self.assertRaisesRegex(RuntimeError, 'render stopped'):
            self.doc.init('发布')
        self.assertEqual(self.snapshot(), {})
        self.fail_render = False
        self.assertEqual(self.doc.init('发布').id, 'v001')

    def test_failed_render_preserves_saved_files_and_pending_edit(self):
        self.doc.init('发布')
        self.doc.move('edited')
        before = self.snapshot()
        self.fail_render = True
        with self.assertRaisesRegex(RuntimeError, 'render stopped'):
            self.doc.save('试摆')
        self.assertEqual(self.snapshot(), before)
        self.fail_render = False
        self.assertEqual(self.doc.save('试摆').id, 'v002')

    def test_failed_pointer_replace_preserves_saved_files_and_pending_edit(self):
        self.doc.init('发布')
        self.doc.move('edited')
        before = self.snapshot()
        replace = Path.replace

        def fail_only_state(source, target):
            if target == self.root / 'document.json':
                raise PermissionError('test: pointer replace failed')
            return replace(source, target)

        with patch.object(Path, 'replace', fail_only_state):
            with self.assertRaisesRegex(PermissionError, 'pointer replace failed'):
                self.doc.save('试摆')
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(self.doc.save('试摆').id, 'v002')

    def test_invalid_destination_label_blocks_restore_before_writing(self):
        self.doc.init('发布')
        self.doc.move('edited')
        self.doc.save('试摆')
        self.doc.restore('v001')
        path = self.root / 'versions/v002/version.json'
        meta = json.loads(path.read_text(encoding='utf-8'))
        meta['label'] = '\ud800'  # JSON can escape this, but the label cannot be displayed as UTF-8.
        path.write_text(json.dumps(meta), encoding='utf-8')
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, 'v002.*version.json'):
            self.doc.restore('v002')
        self.assertEqual(self.snapshot(), before)


if __name__ == '__main__':
    unittest.main(verbosity=2)
