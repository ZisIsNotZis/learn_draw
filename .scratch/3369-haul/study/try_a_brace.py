"""Does giving A the brace B already has make the picture read heavy? Measure it, do not assume.

WHY THIS EXISTS. Two independent blind readers of r10f (readers t and u, delivered 03:5x) disagreed
about the verdict -- t said LIGHT-ish 0.6, u said HEAVY 0.6 -- and agreed, unprompted, on the cause:

  t: "the left worker stands dead upright -- feet flat y460-490, both legs straight, no counter-lean
      ... Two halves of the drawing disagree about the weight. The one change that would flip me:
      give the left worker a backward lean and a bent knee."
  u: "Against 'heavy': the left figure stands almost upright, one hand, load tucked under his arm
      against his hip, no knee bend, no lean... Any reader who lands on 'light' is probably reading
      that figure."

That is a specific, predicted lever, which is why it is worth one experiment rather than another
guess. It is also NOT what r10 changed: r10 changed B's pose (R21) and added the cast shadow, and
both readers credit B's brace and the shadow as the only heavy cues in the frame.

METHOD. Copies build-haul.py, haul/ and vendor/ into study/work/<name>/, patches world.py, builds,
then prints the same pose numbers probes/r9pose.py prints (trunk lean, front-knee flexion, stance,
shoulder->hand span) so the variants can be compared without opening a picture. Writes the full PNG
and two 2x crops per variant under study/work/<name>/.

Usage:  .venv/bin/python study/try_a_brace.py NAME            (NAME = a0, a1, ... see VARIANTS)
        .venv/bin/python study/try_a_brace.py NAME --pose     (numbers only, no build)
"""
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent          # .../3369-haul/study
SLICE = HERE.parent                              # .../3369-haul
WORK = HERE / "work"

# A is seen from behind, on the landing, with the load's upper end at x=-74.1, y=196.8 and A's hip
# at (-89.0, 194.0), i.e. the load hangs 15 cm to A's +x. Under a load the hips go TOWARD the load
# and the trunk goes AWAY from it; B does exactly this (hip x=30.0, neck x=22.0 -> -7.6 deg) and
# both readers credit that brace. So A's hip moves +x and A's neck moves -x.
VARIANTS = {
    # baseline: the frozen r10f numbers, so every row below is a difference from a measured pose
    "a0": {},
    # sink 6 cm, hips 5 cm toward the load, trunk 9 cm back: the same shape as B's brace, dialled to
    # A's smaller scale. Knee follows the hip, because a knee is a joint, not an interpolation point.
    "a1": {"A_HIP = (-89.0, LANDING_Y + 86.0)": "A_HIP = (-84.0, LANDING_Y + 80.0)",
           "A_NECK = (-89.5, LANDING_Y + 146.0)": "A_NECK = (-93.0, LANDING_Y + 140.0)",
           "A_SHOULDER_FRONT = (-84.5, LANDING_Y + 126.0)":
               "A_SHOULDER_FRONT = (-88.0, LANDING_Y + 120.0)",
           "A_SHOULDER_BACK = (-94.0, LANDING_Y + 135.0)":
               "A_SHOULDER_BACK = (-97.0, LANDING_Y + 129.0)",
           "A_KNEE_FRONT = (-69.0, LANDING_Y + 41.0)": "A_KNEE_FRONT = (-66.0, LANDING_Y + 37.0)",
           "A_KNEE_BACK = (-91.0, LANDING_Y + 43.0)": "A_KNEE_BACK = (-87.0, LANDING_Y + 40.0)",
           # the head MUST travel with the neck. The first cut of this variant moved the shoulders
           # and neck 6 cm down and left A_HEAD at 158, which opened an 18 cm gap and drew a
           # detached head floating above the collar -- visible at 2x, and exactly the "unnameable
           # separate object" defect this slice keeps re-learning. Head offset from the neck,
           # (1.5, 12) cm, is preserved rather than re-invented.
           "A_HEAD = (-88.0, LANDING_Y + 158.0)": "A_HEAD = (-91.5, LANDING_Y + 152.0)"}, 
    # a2: half of a1's lean, full sink. Tests whether the sink alone reads, or the lean is the lever.
    "a2": {"A_HIP = (-89.0, LANDING_Y + 86.0)": "A_HIP = (-86.0, LANDING_Y + 80.0)",
           "A_NECK = (-89.5, LANDING_Y + 146.0)": "A_NECK = (-91.0, LANDING_Y + 140.0)",
           "A_SHOULDER_FRONT = (-84.5, LANDING_Y + 126.0)":
               "A_SHOULDER_FRONT = (-86.5, LANDING_Y + 120.0)",
           "A_SHOULDER_BACK = (-94.0, LANDING_Y + 135.0)":
               "A_SHOULDER_BACK = (-95.5, LANDING_Y + 129.0)",
           "A_KNEE_FRONT = (-69.0, LANDING_Y + 41.0)": "A_KNEE_FRONT = (-67.5, LANDING_Y + 38.0)",
           "A_KNEE_BACK = (-91.0, LANDING_Y + 43.0)": "A_KNEE_BACK = (-89.0, LANDING_Y + 40.0)",
           "A_HEAD = (-88.0, LANDING_Y + 158.0)": "A_HEAD = (-89.5, LANDING_Y + 152.0)"},
}


def lean(hip, neck):
    return math.degrees(math.atan2(neck[0] - hip[0], neck[1] - hip[1]))


def flex(hip, knee, foot):
    a, b, c = (np.array(p, float) for p in (hip, knee, foot))
    u, v = a - b, c - b
    return math.degrees(math.acos(max(-1.0, min(1.0, float(u @ v) /
                                                 (np.linalg.norm(u) * np.linalg.norm(v))))))


def pose_report(W, tag=""):
    lines = []
    for name, hip, neck, kneef, footf in (("A", W.A_HIP, W.A_NECK, W.A_KNEE_FRONT, W.A_FOOT_FRONT),
                                          ("B", W.B_HIP, W.B_NECK, W.B_KNEE_FRONT, W.B_FOOT_FRONT)):
        lines.append(f"{tag}{name}: trunk lean {lean(hip, neck):+6.1f} deg | front knee "
                     f"{flex(hip, kneef, footf):5.1f} deg | hip height {hip[1]:6.1f} cm")
    for name, sh, hand, upper, fore in (("A near", W.A_SHOULDER_FRONT, W.A_HAND_NEAR, 32.0, 28.0),
                                        ("B near", W.B_SHOULDER_FRONT, W.B_HAND_NEAR, 31.0, 27.0)):
        span = math.dist(sh, hand)
        lines.append(f"{tag}{name}: shoulder->hand {span:5.2f} cm of {upper + fore:.1f} "
                     f"(margin {upper + fore - span:+.2f} cm)")
    return lines


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "a0"
    if name not in VARIANTS:
        raise SystemExit(f"unknown variant {name}; have {', '.join(VARIANTS)}")
    work = WORK / name
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    shutil.copy2(SLICE / "build-haul.py", work / "build-haul.py")
    for d in ("haul", "vendor"):
        shutil.copytree(SLICE / d, work / d,
                        ignore=shutil.ignore_patterns("__pycache__"))

    w = (work / "haul/world.py").read_text()
    for old, new in VARIANTS[name].items():
        assert old in w, f"patch target not found in world.py: {old!r}"
        w = w.replace(old, new)
    (work / "haul/world.py").write_text(w)

    sys.path.insert(0, str(work))
    sys.path.insert(0, str(work / "vendor"))
    for m in [m for m in sys.modules if m == "haul" or m.startswith("haul.")]:
        del sys.modules[m]
    from haul import world as W
    for line in pose_report(W, f"{name} "):
        print(line)

    if "--pose" in sys.argv:
        return

    out = work / "out"
    r = subprocess.run([sys.executable, "build-haul.py", "--out", str(out)], cwd=str(work),
                       capture_output=True, text=True)
    print("build exit", r.returncode)
    if r.returncode:
        print(r.stdout[-1200:], r.stderr[-2000:])
        raise SystemExit(1)
    import json
    rep = json.loads((out / "build-report.json").read_text())
    print(f"pieces {rep['pieces']} faces {rep['faces']} paths {rep['visible_paths']}")
    print(f"svg {rep['svg_sha256'][:16]}\npng {rep['png_sha256'][:16]}")
    for k in ("a_hand_across_edge_cm", "b_hand_across_edge_cm", "a_elbow_cm", "hand_span_cm"):
        if k in rep.get("contact", {}):
            print(f"  {k} {rep['contact'][k]}")

    from PIL import Image
    im = Image.open(out / "artwork.png").convert("RGB")
    for tag, box in (("A", (10, 40, 210, 520)), ("B", (280, 250, 460, 660))):
        im.crop(box).resize(((box[2] - box[0]) * 2, (box[3] - box[1]) * 2),
                            Image.NEAREST).save(work / f"pose{tag}2x.png")
    print("wrote", out / "artwork.png")


if __name__ == "__main__":
    main()
