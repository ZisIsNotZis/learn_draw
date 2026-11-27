#!/usr/bin/env python3
"""Build the picture: cel pieces -> the project's depth engine -> SVG -> one PNG through librsvg.

    .venv/bin/python .scratch/3284-newcomer/build-door.py --out OUTDIR

Writes OUTDIR/artwork.svg, OUTDIR/artwork.png and OUTDIR/build-report.json. Reads no image. The
order of the calls below is not the paint order: every piece carries a depth and the depth engine
decides what covers what.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "vendor"))

from vector_visibility import visible_regions  # noqa: E402
from limb import raster  # noqa: E402

from door import world as W  # noqa: E402
from door import parts_a, parts_b, parts_room  # noqa: E402
from door.cel import Cel  # noqa: E402

TITLE = "Someone holds the door; someone brings in a chair"
BACKGROUND = "#2a312e"


def assemble():
    cel = Cel()
    parts_room.room(cel)
    parts_room.doorway(cel)
    parts_room.wet_floor(cel)
    parts_room.lamp(cel)
    parts_b.legs(cel)
    parts_b.body(cel)
    parts_b.head(cel)
    parts_b.arms_and_chair(cel)
    parts_b.drips(cel)
    parts_a.boots(cel)
    parts_a.legs(cel)
    parts_a.body(cel)
    parts_a.head(cel)
    a_arms = parts_a.arms(cel)
    return cel, a_arms


def svg_of(cel):
    parts, seen = [], 0
    for path, colour, part in visible_regions(cel.faces):
        seen += 1
        parts.append(f'<path fill="{colour}" d="{path}" data-part="{part}"/>')
    body = "".join(parts)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W.PAPER_W}" height="{W.PAPER_H}" '
            f'viewBox="0 0 {W.PAPER_W} {W.PAPER_H}">'
            f'<rect width="100%" height="100%" fill="{BACKGROUND}"/>{body}</svg>', seen)


def contacts(a_arms):
    out = {}
    out["b_hand_near_offset_cm"] = round(W.B_HAND_NEAR[0] - W.CH_FRONT_X, 2)
    out["b_hand_far_offset_cm"] = round(W.B_HAND_FAR[0] - W.CH_BACK_X, 2)
    out["b_both_hands_on_one_rail_y_cm"] = [W.B_HAND_NEAR[1], W.B_HAND_FAR[1], W.CH_RAIL_Y]
    out["chair_rail_y_cm"] = W.CH_RAIL_Y
    out["b_hip_y_cm"] = W.B_HIP[1]
    out["a_open_hand_x_cm"] = W.A_HAND_GIVE[0]
    out["door_opening_x_cm"] = [W.OPEN_X0, W.OPEN_X1]
    out["a_open_hand_short_of_opening_cm"] = round(W.A_HAND_GIVE[0] - W.OPEN_X1, 2)
    out["b_foot_front_past_threshold_cm"] = round(W.OPEN_X1 - W.B_FOOT_FRONT[0], 2)
    out["b_foot_back_past_threshold_cm"] = round(W.OPEN_X1 - W.B_FOOT_BACK[0], 2)
    out["a_boot_back_heel_up_cm"] = W.A_HEEL_UP
    out["b_front_boot_off_floor_cm"] = W.B_STEP_UP
    out["elbow_give_cm"] = [round(v, 2) for v in a_arms["give_elbow"]]
    out["figure_gap_cm"] = round(W.A_HIP[0] - W.B_HIP[0], 2)
    # R25: the grip is now measured, not asserted. The knob sat 24 px below the fingertips through
    # r23 and r24 because its position was a literal in another module; a number in the report is
    # the cheapest thing that makes that drift visible on the next build.
    finger_tip_x_cm = W.A_HAND_GIVE[0] - 6.4
    out["a_finger_tip_x_cm"] = round(finger_tip_x_cm, 2)
    out["a_knob_x_cm"] = round(W.KNOB_X, 2)
    out["a_finger_tip_reaches_knob_cm"] = round(W.KNOB_X - finger_tip_x_cm, 2)
    out["a_knob_y_cm"] = round(W.KNOB_Y, 2)
    out["a_grip_vertical_gap_cm"] = round(abs(W.A_HAND_GIVE[1] - W.KNOB_Y), 2)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    cel, a_arms = assemble()
    svg, paths = svg_of(cel)
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    svg_path = out / "artwork.svg"
    svg_path.write_text(svg, encoding="utf8")
    png_path = out / "artwork.png"
    raster(svg, png_path, W.PAPER_W, W.PAPER_H)
    report = dict(title=TITLE, pieces=len(cel.log), faces=len(cel.faces), visible_paths=paths,
                  paper=[W.PAPER_W, W.PAPER_H],
                  svg_sha256=hashlib.sha256(svg_path.read_bytes()).hexdigest(),
                  svg_bytes=svg_path.stat().st_size,
                  png_sha256=hashlib.sha256(png_path.read_bytes()).hexdigest(),
                  rasteriser="librsvg-2 via cairo (no browser on this host)", reads_images=False,
                  contact=contacts(a_arms))
    (out / "build-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf8")
    print(json.dumps({k: report[k] for k in ("pieces", "faces", "visible_paths", "svg_sha256",
                                             "png_sha256")}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
