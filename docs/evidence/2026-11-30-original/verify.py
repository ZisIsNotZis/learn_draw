#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Replay an original SVG evidence package with Python 3.11+ and compare exact bytes.

Only build.py and the two vendored modules are staged for each replay. This
checks portable inputs and deterministic output; it is not a security sandbox.
Run only builds you trust. The optional PNG preview is not a replay input.
"""
import argparse
import hashlib
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile

INPUTS = ('build.py', 'construction.py', 'vector_visibility.py')
OUTPUTS = ('artwork.svg', 'construction.json')
CASES = (
    ('isolated', ('-I', '-S', '-B'), None),
    ('hash seed 1', ('-P', '-s', '-S', '-B'), '1'),
    ('hash seed 2', ('-P', '-s', '-S', '-B'), '2'),
)


class VerificationError(Exception):
    pass


def read_regular(path):
    if not stat.S_ISREG(path.lstat().st_mode):
        raise VerificationError(f'not a regular file: {path}')
    data = path.read_bytes()
    if not data:
        raise VerificationError(f'empty file: {path}')
    return data


def digest(data):
    return hashlib.sha256(data).hexdigest()


def replay(label, flags, seed, sources, expected, scratch):
    # Seeded runs cannot use -I (it ignores PYTHONHASHSEED). Instead pass a
    # fixed environment and use -P/-s/-S to exclude unsafe paths and site code.
    env = {'LC_ALL': 'C', 'TZ': 'UTC'}
    if os.name == 'nt':
        env['SystemRoot'] = os.environ['SystemRoot']
    if seed is not None:
        env['PYTHONHASHSEED'] = seed
    with tempfile.TemporaryDirectory(prefix='original-replay-', dir=scratch) as tmp:
        root = Path(tmp).resolve()
        source, output = root / 'source', root / 'output'
        source.mkdir()
        output.mkdir()
        for name, data in sources.items():
            (source / name).write_bytes(data)
        try:
            subprocess.run(
                [sys.executable, *flags, 'build.py', '--out', str(output)],
                cwd=source, env=env, stdin=subprocess.DEVNULL, check=True, timeout=60,
            )
        except (OSError, subprocess.SubprocessError) as exc:
            raise VerificationError(f'{label}: build failed: {exc}') from exc

        if output.is_symlink() or not output.is_dir():
            raise VerificationError(f'{label}: build replaced the output directory')
        found = {p.name for p in output.iterdir()}
        if found != set(OUTPUTS):
            raise VerificationError(
                f'{label}: output entries do not match: '
                f'missing={sorted(set(OUTPUTS) - found)}, extra={sorted(found - set(OUTPUTS))}'
            )
        for name, reference in expected.items():
            actual = read_regular(output / name)
            if actual != reference:
                raise VerificationError(
                    f'{label}: {name} differs: shipped sha256={digest(reference)}, '
                    f'replayed sha256={digest(actual)}'
                )
    print(f'{label}: both outputs match byte-for-byte', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('package', nargs='?', type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument('--scratch', type=Path, required=True, help='existing parent directory for temporary replays')
    args = parser.parse_args()
    if sys.version_info < (3, 11):
        parser.error('Python 3.11 or newer is required')
    try:
        sources = {name: read_regular(args.package / name) for name in INPUTS}
        expected = {name: read_regular(args.package / name) for name in OUTPUTS}
        for label, flags, seed in CASES:
            replay(label, flags, seed, sources, expected, args.scratch)
    except (OSError, VerificationError) as exc:
        parser.exit(1, f'verification failed: {exc}\n')
    for name, data in expected.items():
        print(f'sha256 {digest(data)}  {name}')


if __name__ == '__main__':
    main()
