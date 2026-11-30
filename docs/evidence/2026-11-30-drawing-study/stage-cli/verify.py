#!/usr/bin/env python3
"""Exercise the frozen draw.py patch offline from the pinned public Git objects."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

BASE = "93cd64d48a1ee744a7c1baf628f56e6ea2aa590b"
HISTORICAL = "5b8b1f7e3961c79d0834ceb942da62f3d0c6fc0d"
HISTORICAL_PATH = ".scratch/35-r1-articulated-study/evidence/A-full-figure-waist-r1/artwork.png"
HISTORICAL_BLOB = "34e26ddd1f07f11e2af6286e2369921cb72c8922"
INCLUDES = "/image.jpg\n/scripts/\n/.scratch/00-tooling/baseline/\n"
FLOOR = Path(".scratch/00-tooling/baseline")
STAGE = FLOOR / "stages/waist"
WAIST_SHA = "01e58232b11c30a77c53436566bfc4d8720604a70ef8705da67e41f9587da4f4"
FINISHED_SHA = "b06e3dca0e35f35652a0964346d6a33f6dfaf4e11f2cd90be0d29e8fcf680900"
PATCH_SHA = "dffdf83936aeacfd52bba8874fcc22ba995447c457347b0936f97a5bdd8a4fa0"
DRAW_SHA = "2599847105a5d89bf44a7220ae354b3921a9bdd6ac4074659e821271e33d9220"
HERE = Path(__file__).resolve().parent
PATCH = HERE / "draw-stage-floor.patch"
DRAW = Path("scripts/draw.py")
FIXTURE = HERE / "waist-stage-source.png"
HISTORICAL_REGISTER = HERE / "waist-historical-register.json"
OBJECT_HELP = (f"The selected repository must have commit {BASE} and its checkout objects locally. "
               "A shallow checkout works if that snapshot is cached; a filtered checkout may lack blobs. "
               "See README.md for a manual cache command, then rerun with --repo. No fetch was attempted.")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, why):
    if not condition:
        raise SystemExit(f"FAIL: {why}")


def run(argv, cwd, expected=0, stdin=None, failure=None):
    # The draw CLI inherits this too. Isolate its Git commands from ambient
    # configuration and make a missing object an error rather than a fetch.
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(GIT_ALLOW_PROTOCOL="", GIT_NO_LAZY_FETCH="1", GIT_CONFIG_NOSYSTEM="1",
               GIT_CONFIG_GLOBAL=os.devnull, GIT_ATTR_NOSYSTEM="1", LC_ALL="C")
    try:
        out = subprocess.run(argv, cwd=cwd, input=stdin, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, timeout=90, env=env)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise SystemExit(f"FAIL: {failure or argv[0]}\n{exc}") from None
    require(out.returncode == expected,
            (f"{failure}\n" if failure else "")
            + f"{argv!r}: expected exit {expected}, got {out.returncode}\n"
            + out.stdout.decode(errors="replace"))
    return out.stdout


def git(cwd, *args, stdin=None, failure=None):
    return run(["git", *args], cwd, stdin=stdin, failure=failure)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", type=Path,
                    help="local repo with pinned objects (default: checkout containing this package)")
    ap.add_argument("--capture", action="store_true",
                    help="maintainer only: freeze the selected worktree's integrated script and historical fixture")
    args = ap.parse_args()
    require(sys.version_info >= (3, 11), "use Python 3.11 or newer")
    require(shutil.which("git"), "Git is not on PATH (install Git 2.35 or newer)")
    source = args.repo.resolve() if args.repo is not None else HERE
    if args.repo is not None:
        require(source.is_dir(), f"--repo is not a directory: {source}")
    missing_repo = (f"No usable Git repository at {source}. "
                    "For a detached package, point --repo at a local Git checkout or cache. "
                    "Git 2.35 or newer is required.")
    objects = Path(os.fsdecode(git(source, "rev-parse", "--path-format=absolute", "--git-path", "objects",
                                  failure=missing_repo).rstrip(b"\r\n")))
    require(objects.is_absolute() and objects.is_dir(), f"cannot find the Git object store at {objects}")
    require("\n" not in str(objects) and "\r" not in str(objects), "Git object store path contains a newline")

    if args.capture:
        repo = Path(os.fsdecode(git(source, "rev-parse", "--show-toplevel").strip()))
        old = repo / STAGE / "best.json"
        old_entry = json.loads(old.read_bytes())
        require(old_entry["source_sha256"] == old_entry["artifact_sha256"] ==
                sha(repo / STAGE / "best.png") == WAIST_SHA, "historical register and raster differ")
        historical_address = f"{HISTORICAL}:{HISTORICAL_PATH}"
        require(git(repo, "rev-parse", historical_address).decode().strip() == HISTORICAL_BLOB,
                "historical artwork has a different Git blob")
        original = git(repo, "cat-file", "blob", historical_address)
        require(original == (repo / STAGE / "best.png").read_bytes(), "stage copy differs from original blob")
        FIXTURE.write_bytes(original)
        shutil.copyfile(old, HISTORICAL_REGISTER)
        PATCH.write_bytes(git(repo, "diff", "--no-ext-diff", "--no-textconv", "--full-index",
                              "--binary", BASE, "--", str(DRAW)))
    for bundled in (FIXTURE, PATCH, HISTORICAL_REGISTER):
        require(bundled.is_file(), f"package companion missing: {bundled}")
    require(sha(FIXTURE) == WAIST_SHA, "packaged waist fixture has unexpected bytes")
    require(sha(PATCH) == PATCH_SHA, "packaged patch has unexpected bytes")
    scratch = HERE / ".tmp"
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="stage-floor-rc-", dir=scratch) as temp:
        root = Path(temp) / "checkout"
        root.mkdir()
        git(root, "init", "--quiet", "--template=", "--object-format=sha1")
        (root / ".git/objects/info/alternates").write_bytes(os.fsencode(objects) + b"\n")
        git(root, "cat-file", "-e", f"{BASE}^{{commit}}", failure=f"Pinned commit missing. {OBJECT_HELP}")
        # The replay starts at the snapshot; its parents are unnecessary even
        # if the source cache is shallow. Nothing is written to the source repo.
        (root / ".git/shallow").write_bytes(f"{BASE}\n".encode())
        git(root, "config", "core.autocrlf", "false")
        git(root, "sparse-checkout", "set", "--no-cone", "--stdin", stdin=INCLUDES.encode())
        materialize_error = ("Cannot materialize the pinned snapshot; check local Git objects and disk permissions. "
                             + OBJECT_HELP)
        checkout = git(root, "checkout", "--quiet", "--detach", BASE, failure=materialize_error)
        require(git(root, "rev-parse", "HEAD").decode().strip() == BASE, "wrong checkout base")
        status = git(root, "status", "--porcelain")
        # Some Git versions report missing blobs but still exit zero on checkout.
        require(not status, f"{materialize_error}\nThe disposable checkout differs from its index:\n"
                + (checkout + status).decode(errors="replace"))
        git(root, "apply", "--check", str(PATCH))
        git(root, "apply", str(PATCH))
        require(git(root, "diff", "--name-only").decode().splitlines() == [DRAW.as_posix()],
                "patch touches more than scripts/draw.py")
        require(sha(root / DRAW) == DRAW_SHA, "patched draw.py has unexpected bytes")
        if args.capture:
            require((root / DRAW).read_bytes() == (repo / DRAW).read_bytes(),
                    "patched script differs byte-for-byte from the integrated workspace script")
        print(f"local object store: {objects} (Git transports disabled)", flush=True)
        print(f"base: {BASE}", flush=True)
        print(f"patched scripts/draw.py sha256: {sha(root / DRAW)}", flush=True)
        print(f"patch sha256: {sha(PATCH)}", flush=True)
        version_info = run([sys.executable, "-c", "import sys,cv2,numpy; "
                            "print(sys.version.split()[0], cv2.__version__, numpy.__version__)"], root,
                           failure=f"Cannot import OpenCV (cv2) and NumPy with {sys.executable}. "
                                   "Use an environment with numpy and opencv-python-headless installed; "
                                   "this verifier does not install dependencies.")
        print("Python / OpenCV / NumPy:", version_info.decode().strip(), flush=True)

        (root / ".tmp").mkdir(exist_ok=True)
        fixture = Path(".tmp/waist-stage-source.png")
        shutil.copyfile(FIXTURE, root / fixture)
        stage_png = root / STAGE / "best.png"
        stage_json = root / STAGE / "best.json"
        finished = {path: sha(root / path) for path in (FLOOR / "best.json", FLOOR / "best.png")}
        require(finished[FLOOR / "best.png"] == FINISHED_SHA, "public finished floor differs")
        print(f"reference image.jpg sha256: {sha(root / 'image.jpg')}", flush=True)

        def cli(label, *cli_args, code=0, has=(), lacks=()):
            out = run([sys.executable, str(DRAW), *cli_args], root, expected=code).decode()
            for text in has:
                require(text in out, f"{label}: missing {text!r}\n{out}")
            for text in lacks:
                require(text not in out, f"{label}: unexpected {text!r}\n{out}")
            print(f"\n### {label} — exit {code}\n$ draw.py {' '.join(map(str, cli_args))}\n{out.rstrip()}", flush=True)
            return out

        cli("Record waist stage", "baseline", fixture, "--stage", "waist", "--ref", "image.jpg",
            "--note", "Release candidate: waist-stage byte copy; not the finished floor",
            has=("recorded stage waist", WAIST_SHA[:16], "byte-identical to the source"))
        entry = json.loads(stage_json.read_bytes())
        require(entry["register"] == "stage:waist" and entry["source_sha256"] ==
                entry["artifact_sha256"] == sha(stage_png) == WAIST_SHA, "different recorded artifact")
        require(entry["metrics"] == json.loads((HISTORICAL_REGISTER).read_bytes())["metrics"],
                "replayed measurements differ from the historical register")
        if args.capture:
            shutil.copyfile(stage_json, HERE / "waist-cli-register.json")
        stage_json_sha = sha(stage_json)

        def check(label, slug, *, art=fixture, stage=True, ref=True, **assertions):
            outdir = f".tmp/{slug}"
            extra = (["--stage", "waist"] if stage else []) + (["--ref", "image.jpg"] if ref else [])
            cli(label, "check", art, "--strict", *extra, "--outdir", outdir, **assertions)
            require((root / outdir / "report.txt").is_file(), f"{slug} did not emit a review report")

        check("Local untracked floor: positive", "local-positive",
              has=("strict: PASS vs stage waist", WAIST_SHA[:16] + " hashed on disk", "recorded, unverified"),
              lacks=("vs recorded best:",))
        stage_png.unlink()
        check("Untracked raster absent: unknown, not a skip", "unknown", code=1,
              has=("unproven, not a skip", "strict: floor image unknown"), lacks=("strict: PASS",))
        shutil.copyfile(FIXTURE, stage_png)

        # Temporary fixture commit only. The checkout's starting HEAD remains the public base until
        # here, and this commit (never retained) enables the real H/S index and HEAD comparisons.
        git(root, "add", "-f", stage_png.relative_to(root).as_posix())
        git(root, "-c", "user.name=stage-floor verification", "-c", "user.email=local@example.invalid",
            "-c", "core.hooksPath=/dev/null", "commit", "--quiet", "--no-gpg-sign", "-m", "Track test floor raster")
        rel = stage_png.relative_to(root).as_posix()
        require(git(root, "ls-files", "-t", "--", rel) == f"H {rel}\n".encode(), "expected H index tag")
        check("Tracked floor: positive", "tracked-positive",
              has=("strict: PASS vs stage waist", "byte copy verified at", WAIST_SHA[:16] + " hashed on disk"),
              lacks=("vs recorded best:",))

        shutil.copyfile(root / FLOOR / "best.png", stage_png)
        check("Swap only the on-disk raster", "swap", code=1,
              has=("MISMATCH: floor raster", FINISHED_SHA[:16], "byte copy verified at",
                   "strict: the floor image on disk is not the recorded artifact"), lacks=("strict: PASS",))
        stage_png.unlink()
        require(git(root, "ls-files", "-t", "--", rel) == f"H {rel}\n".encode(), "deletion lost H index tag")
        check("Tracked raster deleted (H)", "deleted", code=1,
              has=("git index still says H", "strict: the floor image this checkout materialised is gone"),
              lacks=("strict: PASS",))

        git(root, "restore", "--", rel)
        git(root, "sparse-checkout", "set", "--no-cone", "--stdin", stdin=(INCLUDES + f"!/{rel}\n").encode())
        require(not stage_png.exists(), "sparse checkout did not exclude the raster")
        require(git(root, "ls-files", "-t", "--", rel) == f"S {rel}\n".encode(), "expected S index tag")
        check("Raster excluded by sparse checkout (S)", "sparse",
              has=("git index says S", "strict: PASS vs stage waist - no floor image in this checkout (never selected)"),
              lacks=("hashed on disk", "vs recorded best:"))
        git(root, "sparse-checkout", "set", "--no-cone", "--stdin", stdin=INCLUDES.encode())
        require(sha(stage_png) == WAIST_SHA, "sparse include did not restore the floor")

        check("Beaten stage floor (public finished PNG as worse draft)", "beaten",
              art=FLOOR / "best.png", code=1,
              has=("STAGE REGRESSION vs waist", "strict: stage waist regressed", "floor raster"),
              lacks=("strict: PASS", "vs recorded best:"))
        check("Same waist draft, separate finished floor", "finished", stage=False, code=1,
              has=("vs recorded best:", "strict: regressed vs recorded best", FINISHED_SHA[:16]),
              lacks=("vs stage waist:", "STAGE REGRESSION", "strict: PASS"))
        check("Measured stage without reference", "stage-no-ref", ref=False, code=1,
              has=("strict: stage waist declared but no --ref given",), lacks=("strict: PASS",))
        check("Finished gate without reference", "finished-no-ref", stage=False, ref=False,
              has=("ratchet not applicable at the reference-free stage",), lacks=("strict: PASS",))
        require(sha(stage_json) == stage_json_sha, "check modified stage register")
        require(all(sha(root / path) == digest for path, digest in finished.items()),
                "stage operations modified the finished register")
        print("\nPASS: stage register replay and CLI assertions; finished floor unchanged.")


if __name__ == "__main__":
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    main()
