#!/usr/bin/env python3
"""Recheck the local transfer trial, without writing in the author's directory."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
AUTHOR = HERE.parent / '3567-creator'
INTENT = '998473c3549c2f0406b92264306dc4a21e13e5f636963b8fdb05ec4675c24447'
FROZEN = {
    'late-stop.svg': '7242b8560d1c7c51fa0618431322b061982353bf2a651e925780ddb20b1c507b',
    'late-stop.png': 'e180579b6e4b474d5aea5f214e092a293cfd8cef9183b728bb19083ba8021e05',
}


def main():
    if not __debug__:
        raise SystemExit('Run without -O: the geometry checks use assertions.')
    if sha256((AUTHOR / 'INTENT.md').read_bytes()).hexdigest() != INTENT:
        raise SystemExit('The pre-render intent has changed.')
    print('Pre-render intent matches its registered digest.', flush=True)
    sys.path.insert(0, str(AUTHOR))
    from verify import check_geometry, check_output

    frozen = AUTHOR / 'frozen'
    check_geometry()
    check_output(frozen)
    with tempfile.TemporaryDirectory(dir=HERE, prefix='.recheck-') as tmp:
        subprocess.run([sys.executable, '-B', str(AUTHOR / 'paint.py'), '--out', tmp], check=True)
        for name, pinned in FROZEN.items():
            rebuilt = (Path(tmp) / name).read_bytes()
            digest = sha256(rebuilt).hexdigest()
            if rebuilt != (frozen / name).read_bytes() or digest != pinned:
                raise SystemExit(f'Frozen or rebuilt file differs from the registered release: {name}')
            print(f'{name}: {len(rebuilt)} bytes, SHA-256 {digest}')


if __name__ == '__main__':
    main()
