"""Locate the enclosing checkout and make its scripts/ importable.

The pack lives at .scratch/<name>/ while authoring and at docs/evidence/<pack>/
once published, so a fixed parent-depth does not work. Walk up for scripts/draw.
"""
import sys
from pathlib import Path


def scripts_dir():
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "scripts" / "draw").is_file():
            return parent / "scripts"
    raise SystemExit("check: cannot find the enclosing checkout (no scripts/draw above this file)")


def add_to_path():
    d = str(scripts_dir())
    if d not in sys.path:
        sys.path.insert(0, d)
    return d
