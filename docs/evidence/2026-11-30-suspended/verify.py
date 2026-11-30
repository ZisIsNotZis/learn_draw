#!/usr/bin/env python3
"""Replay the held-out construction kit without using its reference or preview."""

import argparse
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

SOURCES = ("build.py", "vector_visibility.py")
OUTPUTS = ("artwork.svg", "construction.json")
TIMEOUT_SECONDS = 120


class VerificationError(Exception):
    pass


def kit_file(kit, name):
    path = kit / name
    if path.is_symlink() or not path.is_file():
        raise VerificationError(f"kit needs a regular file: {name}")
    return path


def replay(kit, scratch, run):
    # Each process gets fresh source copies, an empty cwd, and a separate output directory.
    root = scratch / f"run-{run}"
    source, cwd, out = (root / name for name in ("source", "cwd", "out"))
    for directory in (source, cwd, out):
        directory.mkdir(parents=True)
    for name in SOURCES:
        shutil.copyfile(kit_file(kit, name), source / name)
    try:
        result = subprocess.run(
            [sys.executable, "-I", "-S", str(source / "build.py"), "--out-dir", str(out)],
            cwd=cwd,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=TIMEOUT_SECONDS,
            check=False,
        )
    except subprocess.TimeoutExpired as error:
        raise VerificationError(f"run {run}: build timed out after {TIMEOUT_SECONDS}s") from error
    if result.returncode:
        lines = result.stdout[-500:].decode("utf-8", errors="replace").strip().splitlines()
        detail = f": {lines[-1]}" if lines else ""
        raise VerificationError(f"run {run}: build exited {result.returncode}{detail}")
    artifacts = {}
    for name in OUTPUTS:
        path = out / name
        if path.is_symlink() or not path.is_file():
            raise VerificationError(f"run {run}: no regular {name} produced")
        artifacts[name] = path.read_bytes()
    return artifacts


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kit", type=Path, default=Path(__file__).resolve().parent,
                        help="kit directory (default: adjacent to verify.py)")
    parser.add_argument("--scratch", type=Path,
                        help="existing directory for a disposable child (default: system temp)")
    args = parser.parse_args(argv)
    try:
        expected_paths = {name: kit_file(args.kit, name) for name in OUTPUTS}
        parent = args.scratch.resolve() if args.scratch is not None else None
        with TemporaryDirectory(prefix="held-out-replay-", dir=parent) as temp:
            scratch = Path(temp).resolve()
            results = [replay(args.kit, scratch, run) for run in (1, 2)]
            expected = {name: path.read_bytes() for name, path in expected_paths.items()}
            mismatches = [f"run {run}: {name}" for run, actual in enumerate(results, 1)
                          for name in OUTPUTS if actual[name] != expected[name]]
            if mismatches:
                raise VerificationError("byte mismatch: " + "; ".join(mismatches))
    except (OSError, VerificationError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("OK: both isolated runs match artwork.svg and construction.json byte for byte")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
