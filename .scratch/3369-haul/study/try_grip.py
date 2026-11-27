"""Does the hand read as a HAND? Five structural faults measured on the crops, nine variants.

WHAT THE CROPS OF r10f ACTUALLY SHOW (6x, both grips, study/work/base_grip{A,B}6x.png). The grip is
not read as a hand. It is a BROWN EGG -- one smooth oval -- with a PALE LOBE floating above it and a
second small oval on the wrist's side. Five blind readers in five vocabularies said the same thing:
"no wrist, no finger separation", "a flat lump", "the outline colour is the cuff's", "a mitt".

FAULT 1 -- the thumb is drawn OUTSIDE the palm. `th` spans across = across_heel+0.15 .. -1.90, i.e.
-5.25 .. -7.30 cm from the drawn edge, while the mitt's own face reach is knuckle_cm - ha_in. ~90 % of
the thumb's area lies off the palm's silhouette, so only its ink describes it. On the crop that is
the pale oval at the top. The docstring calls this the "unnameable debris" defect and claims it is
fixed; it fixed the thumb's START point, not its body.

FAULT 2 -- there is no wrist. The mitt is `wide` = 6.55 cm on both sides of the grip and nothing
narrows at the wrist point the sleeve is solved to, so the hand meets the sleeve at its own full
width. NOT PATCHED HERE: it needs hand() rebuilt from a wrist outward.

FAULT 3 -- the mitt reaches the load's own outer edge. knuckle_cm 2.0 + ha_out 2.32 = 4.32 cm, and
the side band is SIDE_PX/SCALE = 4.23 cm. `probe_edge_seen.py` on r10f: edge legible in 25 % of hand
columns at A, 5 % at B; band covered 75 % / 95 %.

FAULT 4 -- THE FINGERS ARE NOT DRAWN AT ALL. Measured by study/probe_part_area.py on r10f: the finger
capsules keep 0.0 px^2 of visible area at A and B (a-finger2 and b-finger2 report 0.0; a-finger0/1 do
not appear in the visible list) while the palms keep 324 and 1095 px^2. Cause: capsules are emitted at
`base + 0.36`, the mitt silhouette at `base + 0.40` -- the palm's fill is IN FRONT of the fingers it
is meant to be lying on, and the depth engine erases them as instructed. Every "no finger separation"
verdict from r6 to r10 is a comment about a picture in which the fingers do not exist.

FAULT 5 -- and when brought in front (g5) they still do not appear, because they are drawn MID-PALM.
`across_tip - 1.90` was measured when TIP_BANDS was 1.55 (across_tip 6.55 cm), putting the capsules at
4.65 cm, just inside the band's outer edge at 4.23. R19 pulled TIP_BANDS to 1.02 (across_tip 3.67) and
nobody re-derived the offset, so the capsules now sit at 1.77 cm -- the middle of the palm. Same
datum-error family as the r6 half-width bug, one axis over.

VARIANTS (each patches only parts_grip.py, built into study/work/<name>/out)
  g0  baseline = r10f, for a like-for-like crop
  g1  FAULT 3: knuckle station 2.0 -> 0.90, mitt outer reach 4.32 -> 1.10 cm
  g2  FAULT 3 harder: station 0.55, outer reach 0.80 cm
  g3  FAULT 1: thumb's body inside the palm, only its tip past the heel
  g4  g1 + g3
  g5  FAULT 4 alone: capsules in front of the palm (base+0.36 -> base+0.44)
  g6  g1 + g3 + g5
  g7  g6 + FAULT 5: capsules centred on across_tip-1.25, spanning 1.15..3.67 cm
  g8  g7 with the capsules spread further apart, so band colour can survive between them

Usage: .venv/bin/python study/try_grip.py g8
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLICE = HERE.parent
WORK = HERE / "work"

OLD_KNUCKLE = ("    knuckle_cm = 2.0                                  "
               "# mid-band: 2.3 cm short of the band's edge")
OLD_HAOUT = ("    ha_out = max(0.6, across_tip - knuckle_cm)        "
             "# to the fingers, still on the band")
OLD_THUMB = """    th = [GRIP(sgn * wide * 0.80, across_heel + 0.15),
          GRIP(sgn * wide * 1.12, across_heel - 1.20),
          GRIP(sgn * wide * 0.62, across_heel - 1.90),
          GRIP(sgn * wide * 0.30, across_heel - 0.55)]"""
OLD_NAIL = """    n = [GRIP(sgn * wide * 0.66, across_heel - 1.62),
         GRIP(sgn * wide * 0.86, across_heel - 1.22),
         GRIP(sgn * wide * 0.46, across_heel - 1.30)]"""
OLD_FINGER_DEPTH = '        _poly(cel, f"{tag}-finger{i}", c, base + 0.36, shade(tone, 0.97), ' \
                   'ink=ink(tone))'
NEW_FINGER_DEPTH = '        _poly(cel, f"{tag}-finger{i}", c, base + 0.44, shade(tone, 0.97), ' \
                   'ink=ink(tone))'
OLD_FINGER_ACROSS = "                          across_tip - 1.90 + 1.25 * math.sin(t)))"
NEW_FINGER_ACROSS = "                          across_tip - 1.25 + 1.25 * math.sin(t)))"
OLD_FINGER_SPREAD = "        for i, s in enumerate((-0.60, 0.0, 0.60)):"
NEW_FINGER_SPREAD = "        for i, s in enumerate((-0.72, 0.0, 0.72)):"

NEW_THUMB = """    th = [GRIP(sgn * wide * 0.50, across_heel + 1.20),
          GRIP(sgn * wide * 0.94, across_heel - 0.35),
          GRIP(sgn * wide * 0.56, across_heel - 1.10),
          GRIP(sgn * wide * 0.16, across_heel + 0.40)]"""
NEW_NAIL = """    n = [GRIP(sgn * wide * 0.68, across_heel - 0.92),
         GRIP(sgn * wide * 0.88, across_heel - 0.50),
         GRIP(sgn * wide * 0.50, across_heel - 0.58)]"""

MITT = {OLD_KNUCKLE: "    knuckle_cm = 0.90                                 "
                     "# R22: just over the contour",
        OLD_HAOUT: "    ha_out = 0.20                                     "
                   "# R22: mitt stops at 0.05 band"}
THUMB = {OLD_THUMB: NEW_THUMB, OLD_NAIL: NEW_NAIL}
FRONT = {OLD_FINGER_DEPTH: NEW_FINGER_DEPTH}
OUT = {OLD_FINGER_ACROSS: NEW_FINGER_ACROSS}
SPREAD = {OLD_FINGER_SPREAD: NEW_FINGER_SPREAD}

OLD_SIL = '''    knuckle_cm = 2.0                                  # mid-band: 2.3 cm short of the band's edge
    ha_out = max(0.6, across_tip - knuckle_cm)        # to the fingers, still on the band
    ha_in = knuckle_cm - across_heel                   # up the face to the heel (~7.4 cm)
    outline = []
    for k in range(20):
        t = 2.0 * math.pi * k / 20
        s = math.sin(t)
        outline.append(GRIP(sgn * wide * math.cos(t),
                            knuckle_cm + (ha_out if s > 0 else ha_in) * s))
    _poly(cel, f"{tag}-hand", smooth(outline, 3), base + 0.40, tone,
          shade=shade(tone, 0.86), ink=ink(tone))'''

OLD_FINGERS = '''    for i, s in enumerate((-0.60, 0.0, 0.60)):
        c = []
        for k in range(14):
            t = 2.0 * math.pi * k / 14
            c.append(GRIP(sgn * wide * 0.98 * s + 1.65 * math.cos(t),
                          across_tip - 1.90 + 1.25 * math.sin(t)))
        _poly(cel, f"{tag}-finger{i}", c, base + 0.36, shade(tone, 0.97), ink=ink(tone))'''


def new_sil(steps):
    return '''    knuckle_cm = 1.10                                 # R23: the notch floor, between the lobes
    ha_in = knuckle_cm - across_heel
    wrist_p = 0.45                                    # where the sleeve ends, in `wide` units
    outline = []

    def AA(pf, across_cm):
        return GRIP(sgn * wide * pf, across_cm)

    # The face side, wrist -> far end: a WEDGE, not an egg. A hand whose outline is widest where
    # the arm joins has no wrist, and a grip with no wrist has no direction of pull.
    outline.append(AA(wrist_p, across_heel + 1.15))
    outline.append(AA(0.05, across_heel - 0.15))
    outline.append(AA(-0.72, across_heel + 0.30))
    outline.append(AA(-1.00, knuckle_cm - 0.35))
    # Three FINGER LOBES crossing the contour, in the OUTLINE and not as separate pieces:
    # probe_part_area.py measured the separate capsules at 0.0 px^2 visible, and an 8.6 px capsule
    # with a 1.5 px ink ring has no interior left to read. A lobe keeps the band's colour in the
    # notch between two fingers, which is what says "separate fingers".
    for p0, p1 in ((-0.97, -0.62), (-0.50, -0.14), (-0.04, 0.33)):
        outline.append(AA((p0 + p1) / 2.0, across_tip))
        outline.append(AA(p1, knuckle_cm + 0.35))
    outline.append(AA(wrist_p * 0.96, across_tip * 0.30))
    _poly(cel, f"{tag}-hand", smooth(outline, STEPS), base + 0.40, tone,
          shade=shade(tone, 0.86), ink=ink(tone))'''.replace("STEPS", str(steps))


PATCHES = {
    "g0": {},
    "g1": dict(MITT),
    "g2": {OLD_KNUCKLE: "    knuckle_cm = 0.55                                 # R22b: on the contour",
           OLD_HAOUT: "    ha_out = 0.25                                     # R22b"},
    "g3": dict(THUMB),
    "g4": {**MITT, **THUMB},
    "g5": dict(FRONT),
    "g6": {**MITT, **THUMB, **FRONT},
    "g7": {**MITT, **THUMB, **FRONT, **OUT},
    "g8": {**MITT, **THUMB, **FRONT, **OUT, **SPREAD},
    # g9/g10 -- the silhouette itself. Wedge wrist + lobes in the outline, capsules deleted.
    "g9": {OLD_SIL: new_sil(3), OLD_FINGERS: "    pass  # R23: lobes are in the outline now"},
    "g10": {OLD_SIL: new_sil(2), OLD_FINGERS: "    pass  # R23: lobes are in the outline now"},
    # g11/g12: the silhouette AND the thumb (FAULT 1), the two faults that survive at 1:1
    "g11": {OLD_SIL: new_sil(3), OLD_FINGERS: "    pass  # R23: lobes are in the outline now",
            **THUMB},
    "g12": {OLD_SIL: new_sil(2), OLD_FINGERS: "    pass  # R23: lobes are in the outline now",
            **THUMB},
    # FAULT 6 -- B grips where there is no side band. `parts_load.load()` draws the band over
    # `range(2, n-2)` of 17 stations = u 0.125..0.875, so at B's u=0.950 there is no band at all:
    # the face's own round end cap is the only surface there, and `across_tip` (3.67 cm) lands on
    # bare background. Measured on g11's B crop: the lobes hang over the wall at the load's end.
    # g13 moves B's grip inboard to u=0.88 (still 18 cm from the end), inside the band.
    "g13": {OLD_SIL: new_sil(3), OLD_FINGERS: "    pass  # R23: lobes are in the outline now",
            **THUMB,
            'GRIP_U = {"a": 0.130, "b": 0.950}': 'GRIP_U = {"a": 0.130, "b": 0.880}'},
}


def main():
    name = sys.argv[1]
    if name not in PATCHES:
        raise SystemExit(f"unknown variant {name}; have {', '.join(PATCHES)}")
    work = WORK / name
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    shutil.copy2(SLICE / "build-haul.py", work / "build-haul.py")
    for d in ("haul", "vendor"):
        shutil.copytree(SLICE / d, work / d, ignore=shutil.ignore_patterns("__pycache__"))

    # each patch goes to whichever module carries the text it names, so a variant can move a
    # world datum (GRIP_U) and a hand number in one run without being told which file is which
    for old, new in PATCHES[name].items():
        hit = False
        for p in sorted((work / "haul").glob("*.py")):
            src = p.read_text()
            if old in src:
                p.write_text(src.replace(old, new))
                hit = True
        assert hit, f"patch target not found in haul/: {old[:70]!r}"

    out = work / "out"
    r = subprocess.run([sys.executable, "build-haul.py", "--out", str(out)], cwd=str(work),
                       capture_output=True, text=True)
    print("build exit", r.returncode)
    if r.returncode:
        print(r.stdout[-1500:], r.stderr[-2500:])
        raise SystemExit(1)
    rep = json.loads((out / "build-report.json").read_text())
    print(f"pieces {rep['pieces']} faces {rep['faces']} paths {rep['visible_paths']}")
    print(f"svg {rep['svg_sha256'][:16]}  png {rep['png_sha256'][:16]}")
    for k in ("a_hand_across_edge_cm", "b_hand_across_edge_cm", "sag_below_grip_chord_px"):
        v = rep.get("contact", {}).get(k)
        if v is not None:
            print(f"  {k} {v}")

    from PIL import Image
    im = Image.open(out / "artwork.png").convert("RGB")
    for tag, box, z in (("A", (86, 226, 146, 292), 6), ("B", (386, 344, 446, 404), 6)):
        im.crop(box).resize(((box[2] - box[0]) * z, (box[3] - box[1]) * z),
                            Image.NEAREST).save(work / f"grip{tag}{z}x.png")
    print("wrote", out / "artwork.png")


if __name__ == "__main__":
    main()
