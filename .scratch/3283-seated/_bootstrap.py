"""Put the two baseline modules on the path, from a checkout if there is one, else vendored.

Why this exists: the slice must be runnable and auditable as a *copy* (the supervisor's tamper test
ran in `/var/tmp`), and the first version of these scripts located the repository by a fixed
directory depth, which made `verify.py` fail to start outside the checkout. Locating the root by
searching for `scripts/vector_visibility.py`, and falling back to `vendor/`, makes the same code run
in both places.

`vendor/PROVENANCE.md` records where the vendored copies came from and their hashes; the fallback
prints which copy it used, so a reader can tell.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def add_paths(verbose=False):
    """(root_or_None, here, engine_dir) with everything importable."""
    root = None
    probe = HERE
    for _ in range(8):
        if (probe / "scripts" / "vector_visibility.py").is_file():
            root = probe
            break
        probe = probe.parent
    for p in (str(HERE), str(HERE / "vendor")):
        if p not in sys.path:
            sys.path.insert(0, p)
    engine = None
    if root is not None:
        for p in (str(root), str(root / ".scratch" / "3279-original")):
            if p not in sys.path:
                sys.path.append(p)
        engine = root
    if verbose:
        print(f"bootstrap: repo root {root if root else 'not found; using vendor/'}", file=sys.stderr)
    return root, HERE, engine or (HERE / "vendor")
