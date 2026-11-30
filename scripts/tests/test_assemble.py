"""Rigid parts, depth, and the public browser-free authoring command."""
from copy import deepcopy
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import yaml
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
from assemble import compile_svg, scene

SAMPLE = ROOT / 'docs/evidence/2026-11-30-author-loop/desk-sign.yaml'


def box(fill='#88aa99'):
    return {'size': [8, 2, 6], 'fill': fill}


def study(parts):
    return {'frame': [100, 80], 'camera': {'origin': [50, 60], 'yaw': 0, 'pitch': 0},
            'parts': parts}


class AssemblyTests(unittest.TestCase):
    def test_hinge_is_fixed_but_panel_and_child_move(self):
        spec = study({'stand': {'boxes': {'base': box()}},
                      'lid': {'parent': 'stand', 'at': [0, 0, 6], 'tip': 65,
                              'boxes': {'panel': box()}},
                      'mark': {'parent': 'lid', 'at': [0, 3, 0],
                               'boxes': {'band': box()}}})
        modified = deepcopy(spec)
        modified['parts']['lid']['tip'] = 42
        orig = scene(spec)[3]
        new = scene(modified)[3]
        self.assertEqual(orig[:12], new[:12])  # unrelated support geometry is untouched
        self.assertEqual(orig[12][0][0], new[12][0][0])  # endpoint on the axis
        self.assertNotEqual(orig[12][0][1], new[12][0][1])  # endpoint off the axis
        self.assertNotEqual(orig[24:], new[24:])  # child inherits rotation

    def test_front_box_hides_far_box_not_by_declaration_order(self):
        parts = {'near': {'at': [0, 4, 0], 'boxes': {'block': box('#aa6622')}},
                 'far': {'at': [0, -4, 0], 'boxes': {'block': box('#668899')}}}
        for order in (parts, dict(reversed(list(parts.items())))):
            svg = compile_svg(study(order))
            self.assertIn('data-part="near.block"', svg)
            self.assertNotIn('data-part="far.block"', svg)
        parts['near']['at'][0] = 3  # overlap is partial: don't just discard the far part
        self.assertIn('data-part="far.block"', compile_svg(study(parts)))

    def test_real_cli_compile_edit_and_fail_without_renderer(self):
        scratch = ROOT / '.tmp'
        scratch.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix='test-assemble-', dir=scratch) as run:
            work = Path(run)
            source, out = work / 'study.yaml', work / 'draft.svg'
            text = SAMPLE.read_text(encoding='utf-8')
            env = dict(os.environ, CHROME_HEADLESS_SHELL=str(work / 'not-a-browser'))

            def command():
                return subprocess.run([str(ROOT / 'scripts/draw'), 'assemble', str(source),
                                       '-o', str(out)], cwd=work, text=True,
                                      capture_output=True, timeout=15, env=env)

            svgs = []
            for document in (text, text.replace('tip: 62', 'tip: 48'), text):
                source.write_text(document, encoding='utf-8')
                result = command()
                self.assertEqual(result.returncode, 0, result.stderr)
                svgs.append(out.read_bytes())
            self.assertNotEqual(svgs[0], svgs[1])
            self.assertEqual(svgs[0], svgs[2])
            tags = {el.get('data-part') for el in ElementTree.fromstring(svgs[0])}
            self.assertTrue({'sign.panel', 'sign.title-mark', 'sign.subtitle-mark'} <= tags)
            for invalid, expected in [
                (text.replace('parent: stand', 'parent: missing'), 'name an earlier part'),
                (text.replace('tip: 62', 'tip: .nan'), 'expected a number'),
                (text.replace('tip: 62', 'tip: 62\n    tip: 63'), 'duplicate mapping key'),
                (text.replace('tip: 62', 'tilt: 62'), 'expected keys'),
            ]:
                source.write_text(invalid, encoding='utf-8')
                result = command()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(expected, result.stderr)
                self.assertNotIn('Traceback', result.stderr)
                self.assertEqual(out.read_bytes(), svgs[0])  # no loss on invalid edit

    def test_cli_tip_comparison_is_read_only_and_matches_normal_builds(self):
        scratch = ROOT / '.tmp'
        scratch.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix='test-poses-', dir=scratch) as run:
            work = Path(run)
            source, out = work / 'study.yaml', work / 'poses.svg'
            document = SAMPLE.read_bytes()
            source.write_bytes(document)

            def command(*angles):
                return subprocess.run([str(ROOT / 'scripts/draw'), 'assemble', str(source),
                                       '-o', str(out), '--compare-tip', *angles],
                                      cwd=work, text=True, capture_output=True, timeout=15)

            result = command('sign', '62', '48', '-5')
            self.assertEqual(result.returncode, 0, result.stderr)
            sheet = out.read_bytes()
            root = ElementTree.fromstring(sheet)
            ns = {'s': 'http://www.w3.org/2000/svg'}
            self.assertEqual([el.text for el in root.findall('s:text', ns)], ['62°', '48°', '-5°'])
            panels = root.findall('s:svg', ns)
            self.assertEqual(len(panels), 3)
            self.assertEqual(len({panel.attrib['viewBox'] for panel in panels}), 1)
            ids = [el.attrib['id'] for el in root.iter() if 'id' in el.attrib]
            self.assertEqual(len(ids), len(set(ids)))
            for angle, panel in zip((62, 48, -5), panels):
                spec = yaml.safe_load(document)
                spec['parts']['sign']['tip'] = angle
                normal = ElementTree.fromstring(compile_svg(spec))
                attrs = lambda tile: [{k: v for k, v in el.attrib.items() if k != 'id'} for el in tile]
                self.assertEqual(attrs(panel), attrs(normal))
            for args, error in [
                (('missing', '1', '2'), 'unknown part'),
                (('sign', '12'), '2–5 angles'),
                (('sign', '1', '2', '3', '4', '5', '6'), '2–5 angles'),
                (('sign', '1', 'flat'), 'invalid angle'),
                (('sign', '1', 'nan'), 'expected a number'),
                (('sign', '1', '361'), 'expected a number'),
            ]:
                with self.subTest(args=args):
                    result = command(*args)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(error, result.stderr)
                    self.assertNotIn('Traceback', result.stderr)
                    self.assertEqual(out.read_bytes(), sheet)
            self.assertEqual(source.read_bytes(), document)


if __name__ == '__main__':
    unittest.main()
