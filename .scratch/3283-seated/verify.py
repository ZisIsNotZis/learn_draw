#!/usr/bin/env python3
"""Acceptance gate for this slice. Read-only, and it recomputes rather than trusts.

    .venv/bin/python .scratch/3283-seated/verify.py
    .venv/bin/python .scratch/3283-seated/verify.py --verbose

Eight claims. Each fails loudly with the reason; none is a skip.

1. **Present** — all three artifacts in both packages, non-empty.
2. **Reproducible** — each package rebuilt into a temporary directory gives the shipped SVG byte
   for byte.
3. **Depth-derived** — path count equals the build report's; no `stroke`, `clip-path`, `opacity`,
   `<g ` or `style=` anywhere in the SVG, so nothing is decided by paint order.
4. **Contacts** — the near sole on the floor, the far sole on the pedal, the hip on the seat, the
   lap's front edge at the knee: re-derived from `seated/world.py` and compared with the report.
5. **The comparison is bound to the shipped bytes.** `evidence/comparison.json` is *recomputed* here
   from the two shipped PNGs and the two shipped SVGs, and must equal what is stored. Every record
   carries both files' SHA-256, so a swapped PNG, a swapped SVG, or a hand-edited JSON all fail.
   This is the check that was missing: an earlier version trusted the JSON, and replacing the
   delivered PNG with the control's left the gate green (supervisor receipt
   `/var/tmp/learn-draw-evidence-binding.NFZ222/receipt.json`).
6. **The comparison says what the picture says** — the candidate must have a lap plane whose top edge
   is horizontal within 5 degrees, its front corner within 2 cm of the knee joint and its underside
   within 2 cm of the slab's floor; the control must have no lap plane; and the seat must be identical
   in both, which is the control's own check that nothing else moved.
7. **The shipped PNG is exactly the shipped SVG rendered** — byte for byte, through librsvg. This is
   the whole-image binding, and it exists because a regional check is not enough: a local patch to the
   delivered PNG (a hand, the needle's eye, part of the near edge) followed by regenerating
   `comparison.json` from the patched file passed every lap and seat measure, while the delivered
   illustration no longer matched its own source (person's receipt
   `/var/tmp/learn-draw-359c054.L4dT52/mismatch.verify.stdout`).
8. **This run wrote nothing** — checked last, against a snapshot taken at entry: whatever this run
   adds fails, and everything present at entry must still be there with the same bytes. Files already
   in the tree when the run began — including a `__pycache__` an earlier version left behind — are
   *inherited*, not this run's work, so an old checkout can re-verify a new artwork with the same
   command, and the report says which files those were. Person's receipt that forced the split:
   `/var/tmp/learn-draw-d386cc4.Xo0eSM/existing.verify.stdout` (the previous version failed on its own
   predecessor's cache while changing nothing itself).
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent

# This gate promises it writes nothing outside a temporary directory. CPython breaks that promise by
# itself: importing `_bootstrap`, `seated.*`, `compare` and the vendored engine caches `__pycache__`
# inside the slice. The supervisor's clean-archive run found it (receipt
# `/var/tmp/learn-draw-f2ea00a.gG15ot`), so the flag is set before any local import, and claim 8 at
# the end of this file asserts the promise instead of merely stating it.
sys.dont_write_bytecode = True


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def snapshot(root):
    """Every file under the slice, by content digest, so a stray write is visible.

    No path is exempt: an earlier version skipped this slice's own review directory, which was a
    hand-waved hole in a claim about *all* of it. Content rather than size+mtime, because the claim
    is about bytes and a rewrite that keeps the length is still a write.
    """
    out = {}
    for p in sorted(root.rglob("*")):
        if p.is_file():
            out[str(p.relative_to(root))] = sha(p)
    return out


def caches(root):
    """Bytecode cache directories currently under the slice."""
    return {str(p.relative_to(root)) for p in root.rglob("__pycache__") if p.is_dir()}


# Taken HERE, before the first local import: a cache written while importing is still this run's
# write, and an earlier draft of this fix snapshotted after the imports and so called such a cache
# "inherited". My own negative control caught that draft: flag reverted, exit 0, and a cache
# this run had just written was reported as inherited. See `RECEIPT.md`, round 4.
ENTRY = snapshot(HERE)
ENTRY_CACHES = caches(HERE)

sys.path.insert(0, str(HERE))
import _bootstrap  # noqa: E402

ROOT, HERE, ENGINE = _bootstrap.add_paths()

CAND = HERE / "evidence" / "A-seated-work"
CTRL = HERE / "evidence" / "control-w4off"
ARTIFACTS = ("artwork.svg", "artwork.png", "build-report.json")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()
    fails = []
    info = {}

    # 1. present
    for pkg in (CAND, CTRL):
        for name in ARTIFACTS:
            f = pkg / name
            if not f.is_file() or f.stat().st_size == 0:
                fails.append(f"MISSING {f.relative_to(HERE)}")

    # 2. reproducible
    rebuilt = {}
    with tempfile.TemporaryDirectory(prefix="verify3283-") as tmp:
        for variant, pkg in (("full", CAND), ("w4off", CTRL)):
            out = Path(tmp) / variant
            # `-B` is not a courtesy to a newer build.py: an old checkout's build.py has no flag of
            # its own, and the rebuild is this gate's subprocess, so its caches would be this run's
            # writes. Set here so the promise does not depend on the child cooperating.
            proc = subprocess.run([sys.executable, "-B", str(HERE / "build.py"), "--out", str(out),
                                   "--variant", variant], capture_output=True, text=True,
                                  env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
            if proc.returncode != 0:
                tail = (proc.stderr.strip().splitlines() or ["(no stderr)"])[-1]
                fails.append(f"BUILD FAILED {variant}: {tail}")
                continue
            a, b = out / "artwork.svg", pkg / "artwork.svg"
            if a.is_file() and b.is_file():
                same = sha(a) == sha(b)
                rebuilt[variant] = {"shipped": sha(b)[:12], "rebuilt": sha(a)[:12], "same": same}
                if not same:
                    fails.append(f"NOT REPRODUCIBLE {variant}: {sha(b)[:12]} vs {sha(a)[:12]}")
    info["reproducible"] = rebuilt

    # 2b. the shipped PNG must BE the shipped SVG rendered, byte for byte.
    #
    # This is the check the person's second receipt showed was missing
    # (`/var/tmp/learn-draw-359c054.L4dT52/mismatch.verify.stdout`): a local patch to the delivered PNG
    # — covering a hand, the needle's eye, part of the near edge — then regenerating
    # `comparison.json` from the patched file, passed every regional measure I had, because those
    # measures only look at the lap and the seat. A whole-image comparison cannot be patched around:
    # either the PNG is this SVG rendered or it is not. The renderer is librsvg via cairo, the same
    # one `build.py` used, and it reproduces both shipped PNGs exactly on this host.
    import limb  # noqa: E402  (vendored or from the checkout)
    for variant, pkg in (("full", CAND), ("w4off", CTRL)):
        svg_path, png_path = pkg / "artwork.svg", pkg / "artwork.png"
        if not svg_path.is_file() or not png_path.is_file():
            continue
        with tempfile.TemporaryDirectory(prefix="whole3283-") as tmp:
            out = Path(tmp) / "rendered.png"
            img = __import__("PIL.Image", fromlist=["Image"]).open(png_path)
            w, h = img.size
            limb.raster(svg_path.read_text(encoding="utf8"), out, w, h)
            a, b = sha(out), sha(png_path)
        whole = a == b
        info.setdefault("whole_image", {})[variant] = {"svg_render": a[:12], "shipped_png": b[:12],
                                                       "same": whole}
        if not whole:
            fails.append(f"SHIPPED PNG IS NOT ITS OWN SVG RENDERED {variant}: {b[:12]} vs {a[:12]} "
                         "(the picture was edited away from its source, or built by other means)")

    # 3. depth-derived
    svg = (CAND / "artwork.svg").read_text(encoding="utf8") if (CAND / "artwork.svg").is_file() else ""
    if svg:
        for bad in ("stroke", "clip-path", "opacity", "<g ", "style="):
            if bad in svg:
                fails.append(f"AUTHORED PAINT construct in SVG: {bad!r}")
        paths = re.findall(r"<path\b", svg)
        report = json.loads((CAND / "build-report.json").read_text(encoding="utf8"))
        if len(paths) != report.get("visible_paths"):
            fails.append(f"PATH COUNT {len(paths)} != report {report.get('visible_paths')}")
        if not paths:
            fails.append("SVG HAS NO PATHS")

    # 4. contacts
    from seated import world as W  # noqa: E402
    if (CAND / "build-report.json").is_file():
        report = json.loads((CAND / "build-report.json").read_text(encoding="utf8"))
        c = report.get("contact", {})
        expect = {
            "near_sole_y": round(W.NEAR_SOLE, 2),
            "far_sole_y": round(W.FAR_SOLE, 2),
            "pedal_top_y": round(W.FAR_SOLE, 2),
            "hip_on_seat_gap": round(W.HIP[1] - W.SEAT_H, 2),
            "lap_front_x": round(W.KNEE[0], 2),
        }
        for k, v in expect.items():
            if abs(float(c.get(k, -999)) - v) > 1e-6:
                fails.append(f"CONTACT {k}: report {c.get(k)} != derived {v}")
        # the hip must sit ON the seat: a small positive gap, the gluteal pad's thickness
        if not 0.0 < float(c.get("hip_on_seat_gap", -1)) < 4.0:
            fails.append(f"HIP not on the seat: gap {c.get('hip_on_seat_gap')} cm")
        # both hands inside their own arms' reach, i.e. the solver's spans are the bones' lengths
        for side in ("near", "far"):
            if abs(float(c.get(f"{side}_upper", 0)) - 32.0) > 1e-6:
                fails.append(f"ARM {side}: upper {c.get(f'{side}_upper')} != 32.0")

    # 5. the comparison must be recomputable from the shipped bytes
    import compare  # noqa: E402  (the same code that wrote the file; recomputed, not trusted)
    recomputed = compare.measure_all()
    stored_path = HERE / "evidence" / "comparison.json"
    if not stored_path.is_file():
        fails.append("MISSING evidence/comparison.json")
    else:
        stored = json.loads(stored_path.read_text(encoding="utf8"))
        if stored != recomputed:
            for key in sorted(set(stored) | set(recomputed)):
                a, b = stored.get(key), recomputed.get(key)
                if a != b:
                    diff = {k: (a.get(k) if isinstance(a, dict) else a,
                                b.get(k) if isinstance(b, dict) else b)
                            for k in set(a or {}) | set(b or {})
                            if (a or {}).get(k) != (b or {}).get(k)} if isinstance(a, dict) and isinstance(b, dict) else (a, b)
                    fails.append(f"COMPARISON STALE for {key}: stored vs recomputed {diff}")
        info["comparison"] = recomputed

        # 6. and it must say what the picture says
        cand, ctrl = recomputed.get("candidate", {}), recomputed.get("control_w4off", {})
        if not cand.get("has_lap_plane"):
            fails.append("CANDIDATE has no lap plane in its own SVG")
        elif cand.get("lap_top_edge_angle_deg") is None or abs(cand["lap_top_edge_angle_deg"]) > 5.0:
            fails.append(f"CANDIDATE lap's top edge is not horizontal: {cand.get('lap_top_edge_angle_deg')} deg")
        if ctrl.get("has_lap_plane"):
            fails.append("CONTROL also has a lap plane: the comparison is not a comparison")
        # The seat is the control's own check that the two builds differ *only* in the lap. Measured
        # on the shipped files it comes out identical to the pixel (1509 / 1509); an earlier version
        # of this mask differed by 7 px because it counted shared fills, and I briefly loosened the
        # check to a 2 % band instead of fixing the mask. The mask is fixed, so the check is exact
        # again: if anything else moved between the two builds, this fails.
        sc, sk = cand.get("seat_px") or 0, ctrl.get("seat_px") or 0
        if min(sc, sk) < 800:
            fails.append(f"SEAT board barely visible ({sc} / {sk} px): the mass is not on the seat")
        elif sc != sk:
            fails.append(f"SEAT differs ({sc} vs {sk} px): something besides the lap moved "
                         "between the two builds")
        # The knee claim is an image measurement, not a constant. It must be present, and the lap's
        # front corner must land at the knee joint declared in `world` within 2 cm. On a blank or
        # black PNG the measurement is None and this fails — which is the point (an earlier version
        # printed "2 cm" for a black image, because it echoed the source instead of measuring).
        front = cand.get("lap_front_x_cm")
        if front is None:
            fails.append("KNEE claim has no image: the lap's front edge could not be located in the PNG")
        elif abs(front - W.KNEE[0]) > 2.0:
            fails.append(f"LAP front edge {front} cm is not at the knee ({W.KNEE[0]} cm)")
        # and the lowest point of the lap must be its underside, i.e. at the slab's declared floor
        low = cand.get("lap_lowest_y_cm")
        if low is None or abs(low - (W.SEAT_H + 5.2)) > 2.0:
            fails.append(f"LAP underside {low} cm is not at the slab's floor ({W.SEAT_H + 5.2} cm)")

    # 8. this run wrote nothing. Two different questions, and an earlier version answered only the
    #    wrong one: "is there a cache in the slice" is not "did this run write one". An old checkout
    #    that carries a predecessor's `__pycache__` must still be able to verify a new artwork (the
    #    person's receipt). So: whatever is here now must have been here at entry and unchanged, and
    #    anything added — cache or not — fails. A cache that was already there is reported as
    #    inherited and does not fail: it is not this run's work.
    after = snapshot(HERE)
    added = sorted(set(after) - set(ENTRY))
    removed = sorted(set(ENTRY) - set(after))
    changed = sorted(k for k in set(ENTRY) & set(after) if ENTRY[k] != after[k])
    if added or removed or changed:
        detail = ([f"+{k}" for k in added[:6]] + [f"-{k}" for k in removed[:6]]
                  + [f"~{k}" for k in changed[:6]])
        fails.append("THE GATE WROTE INTO THE SLICE, contradicting its own promise: "
                     + ", ".join(detail))
    inherited = sorted(ENTRY_CACHES & caches(HERE))
    fresh = sorted(caches(HERE) - set(inherited))
    if fresh:
        fails.append(f"BYTECODE CACHE CREATED BY THIS RUN: {', '.join(fresh)} "
                     "(start with `python -B` or set `sys.dont_write_bytecode`)")
    info["wrote_nothing"] = {"added": added, "removed": removed, "changed": changed,
                            "caches_inherited": inherited, "caches_created": fresh}

    if args.verbose or fails:
        print(json.dumps(info, indent=2))
    if fails:
        for f in fails:
            print(f"FAIL {f}")
        print(f"RESULT: FAIL ({len(fails)} checks)")
        return 1
    print(f"candidate {sha(CAND / 'artwork.svg')[:12]}  control {sha(CTRL / 'artwork.svg')[:12]}"
          f"  reproducible: both")
    print("RESULT: PASS (present, reproducible, whole-image, depth-derived, contacts, "
          "comparison bound+meaningful, nothing written by this run)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
