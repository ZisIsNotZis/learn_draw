"""Reference-independent tests, each with a fresh module namespace."""
from pathlib import Path
from subprocess import run
import sys

root=Path(__file__).resolve().parents[1]
for test in ('2026-12-26-reach/cloth', '2026-12-26-reach/load',
             '2026-12-24-rib/section', '2026-12-16-ribbon/proof', '2026-12-25-lapedge/cross',
             '2026-12-26-vault/action', '2026-12-26-vault/reveal'):
    run([sys.executable,'-B',str(root/(test+'.py'))],check=True)
