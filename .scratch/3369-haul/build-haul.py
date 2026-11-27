#!/usr/bin/env python3
"""Build the picture: cel pieces -> the project's depth engine -> SVG -> one PNG through librsvg.

    .venv/bin/python .scratch/3369-haul/build-haul.py --out OUTDIR

Writes OUTDIR/artwork.svg, OUTDIR/artwork.png and OUTDIR/build-report.json. Reads no image. The
order of the calls below is not the paint order: every piece carries a depth and the depth engine
decides what covers what.
"""
import argparse
import hashlib
import json
import math
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "vendor"))

from vector_visibility import visible_regions  # noqa: E402

import limb  # noqa: E402

if os.environ.get("HAUL_FORCE_NO_RASTERISER"):
    # verify.py's negative control. R27: this used to raise here, before `from limb import raster`,
    # so what it tested was "the build honours a flag", not "the build cannot run without a
    # rasteriser" -- an independent review caught that (REVIEW.md condition 3). The rasteriser is now
    # genuinely unavailable: `limb.raster` looks its libraries up with `ctypes.util.find_library` at
    # call time, so returning None from that name makes the SVG build run to the end and then fail on
    # the missing symbol, with no PNG written. Nothing else about the build is short-circuited.
    limb.find_library = lambda name: None

from limb import raster  # noqa: E402

from haul import world as W  # noqa: E402
from haul import parts_a, parts_b, parts_grip, parts_load, parts_stair  # noqa: E402

GRIP_DEPTH = parts_grip.GRIP_DEPTH
from haul.cel import Cel  # noqa: E402

TITLE = "Two people bring a mattress down a flight of outside stairs"
BACKGROUND = "#23272a"


def assemble():
    cel = Cel()
    parts_stair.ground(cel)
    parts_stair.wall(cel)
    parts_stair.flight(cel)
    # R21 (r10): the weight cue. The order of these calls is not the paint order -- every piece
    # carries a depth and the engine decides -- so this only has to be called; WHERE the shadow
    # lands is set by its two depth values in parts_load.shadow() (wall+0.10, tread+0.25), which put
    # it in front of the surfaces it darkens and behind the rail, the posts, both figures and the
    # load. Nine revisions had no cast shadow in this frame at all.
    parts_load.shadow(cel)
    # R23 (r11): the carriers' own ground shadows. Five blind readers of r10f and a1 named the
    # absence of any contact shadow as the reason the picture does not read heavy; the load's wall
    # shadow that r10 added is the only mass cue anyone credited. Drawn after the flight so it lands
    # on the tread the reader can see, and behind every boot so each figure stands over its own.
    parts_stair.contact(cel)
    parts_b.boots(cel)
    parts_b.legs(cel)
    parts_b.body(cel)
    b_arms = parts_b.arms_and_grip(cel)
    parts_b.head(cel)
    parts_load.load(cel)
    parts_a.boots(cel)
    parts_a.legs(cel)
    parts_a.body(cel)
    a_arms = parts_a.arms_and_grip(cel)
    parts_a.head(cel)
    return cel, a_arms, b_arms


def svg_of(cel):
    parts, seen = [], 0
    for path, colour, part in visible_regions(cel.faces):
        seen += 1
        parts.append(f'<path fill="{colour}" d="{path}" data-part="{part}"/>')
    body = "".join(parts)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W.PAPER_W}" height="{W.PAPER_H}" '
            f'viewBox="0 0 {W.PAPER_W} {W.PAPER_H}">'
            f'<rect width="100%" height="100%" fill="{BACKGROUND}"/>{body}</svg>', seen)


def contacts(a_arms, b_arms):
    """The numbers that decide whether the picture's one claim is true.

    Every one of these is a distance between a hand and the load, in centimetres of the drawing
    plane, computed here rather than asserted in prose. A hand that has drifted off the slab shows
    up as a positive gap in the report before it is visible in the PNG.
    """
    anchors = parts_load.anchors()
    t, b, up = anchors["top_end"], anchors["bottom_end"], anchors["thickness"]
    out = {}
    out["load_top_end_cm"] = [round(v, 2) for v in t]
    out["load_bottom_end_cm"] = [round(v, 2) for v in b]
    out["load_thickness_cm"] = round((up[0] ** 2 + up[1] ** 2) ** 0.5, 2)

    def gap(p, q):
        return round(((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** 0.5, 2)
    out["a_near_hand_cm"] = [round(v, 2) for v in W.A_HAND_NEAR]
    out["a_far_hand_cm"] = [round(v, 2) for v in W.A_HAND_FAR]
    out["b_near_hand_cm"] = [round(v, 2) for v in W.B_HAND_NEAR]
    out["b_far_hand_cm"] = [round(v, 2) for v in W.B_HAND_FAR]
    out["a_hand_off_top_end_cm"] = gap(W.A_HAND_NEAR, t)
    out["b_hand_off_bottom_end_cm"] = gap(W.B_HAND_NEAR, b)
    out["hand_span_cm"] = gap(W.A_HAND_NEAR, W.B_HAND_NEAR)
    out["load_length_cm"] = gap(t, b)
    out["hand_span_minus_load_cm"] = round(out["load_length_cm"] - out["hand_span_cm"], 2)
    out["a_hand_above_slab_centre_cm"] = round(W.A_HAND_NEAR[0] - t[0], 2)
    out["b_hand_inboard_of_end_cm"] = round(b[0] - W.B_HAND_NEAR[0], 2)
    out["a_elbow_cm"] = [round(v, 2) for v in a_arms["near"]]
    out["b_elbow_cm"] = [round(v, 2) for v in b_arms["near"]]

    # R17: the grip's depth must clear BOTH the load's own nearest piece and the figure's sleeve.
    # The parts_grip docstring claims that build-haul.py checks it, so it has to check it: a hand
    # that is nearer than the load but farther than its own sleeve is drawn underneath its arm,
    # which is the r5 failure with better geometry. Same shape of check as the gaps above: a
    # number, not a promise.
    out["load_nearest_depth"] = max(W.D["load"], W.D["load_band"])
    for who in ("a", "b"):
        hand = GRIP_DEPTH[who]
        out[f"{who}_hand_depth"] = hand
        out[f"{who}_hand_clear_of_load_cm"] = round(hand - out["load_nearest_depth"], 2)
        out[f"{who}_hand_clear_of_sleeve_cm"] = round(hand - W.D[f"{who}_arm"], 2)
        if hand <= out["load_nearest_depth"] or hand <= W.D[f"{who}_arm"]:
            raise SystemExit(f"grip depth for {who} is not above both the load and its sleeve")
    # R18 (r7): the grip datum is now the DRAWN edge, so the old failure has a number. Each hand's
    # silhouette must span the contour: part of it on the face (negative, up the load) and part past
    # the lower edge onto the side band (positive). r6 put every point 3.3 cm on the face side, which
    # is why the skin never reached the silhouette; this refuses to write a report if that returns.
    out["contour_datum"] = "world.contour(u, side): drawn edge, pinched half-width, no smoothing"
    out["grip_slab_width_cm"] = [round(W.SLAB_HALF * 2, 2),
                                round(W.half_width(W.GRIP_U["a"]) * 2, 2),
                                round(W.half_width(W.GRIP_U["b"]) * 2, 2)]
    out["grip_slab_width_cm_legend"] = ["nominal", "drawn at A", "drawn at B"]
    band_cm = round(W.SIDE_PX / W.SCALE, 2)
    out["load_outer_silhouette_cm"] = band_cm
    out["load_outer_silhouette_cm_legend"] = (
        "the load's visible lower boundary, measured from the FACE's drawn edge to the outer edge "
        "of its side band; the object ends there, not at the face edge")
    for who in ("a", "b"):
        tip, palm = parts_grip.hand_span(who)
        out[f"{who}_hand_tip_on_band_cm"] = round(tip, 2)
        out[f"{who}_hand_palm_below_band_cm"] = round(palm, 2)
        # R26: the assertion that matters is that the hand OCCLUDES the load's outer silhouette --
        # fingers inside it (on the band, so there is contact) and palm past it (so the object is
        # visibly supported). The old check only asked for skin on both sides of the FACE edge, which
        # r13 satisfied while every skin pixel stayed above the silhouette; see probe_under.py.
        if not (0.0 < tip < band_cm and palm > band_cm + 1.0):
            raise SystemExit(f"{who}'s hand does not support the load: tip {tip:.2f} cm (must be on "
                             f"the band, 0..{band_cm:.2f}) and palm {palm:.2f} cm (must clear the "
                             f"band by >1 cm)")
    # the sag, signed the way the eye reads it: positive = the middle hangs BELOW the chord between
    # the two grip edges, which is what a carried slab does. r6 measured the opposite sign.
    pa = W.paper(*W.contour(W.GRIP_U["a"], +1))
    pb = W.paper(*W.contour(W.GRIP_U["b"], +1))
    pm = W.paper(*W.contour(0.5, +1))
    out["sag_below_grip_chord_px"] = round(pm[1] - 0.5 * (pa[1] + pb[1]), 1)
    out["grip_crosses_contour"] = True
    # R20 (r9): the trunk lean, as a number. The reason this is here and not in a comment: R14
    # wrote that B leans 8 cm and the drawing measured 0.0 degrees for five revisions, because
    # B_HIP and B_NECK were typed at the same x. A pose claim in prose is not a pose, so the report
    # now carries the angle, and a reader of the JSON can see whether the carrier leans at all.
    for who, hip, neck in (("a", W.A_HIP, W.A_NECK), ("b", W.B_HIP, W.B_NECK)):
        lean = math.degrees(math.atan2(neck[0] - hip[0], neck[1] - hip[1]))
        out[f"{who}_trunk_lean_deg"] = round(lean, 1)
    out["trunk_lean_deg_legend"] = ("hip->neck from vertical; negative = trunk away from the load, "
                                    "hips forward under it, which is what a counter-lean looks like")
    out["riser_cm"], out["tread_cm"] = W.RISER, W.TREAD
    out["px_per_cm"] = W.SCALE
    # the head's own height in pixels: the number that decides whether a face is readable here
    out["head_px"] = round(18.0 * W.SCALE, 1)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    cel, a_arms, b_arms = assemble()
    svg, paths = svg_of(cel)
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    svg_path = out / "artwork.svg"
    svg_path.write_text(svg, encoding="utf8")
    png_path = out / "artwork.png"
    # R31 (r15): check the target before drawing. If the file cannot be replaced, `limb.raster` fails
    # on a bare assert with no message and the reason is invisible. This says the reason up front.
    if png_path.exists() and not png_path.is_file():
        print(f"build-haul.py: NO PNG WAS WRITTEN. {png_path} already exists and is not a file",
              file=sys.stderr)
        print("  (a directory, or something else in the way). The SVG was written; nothing was",
              file=sys.stderr)
        print("  overwritten. Nothing is wrong with the drawing or with librsvg.", file=sys.stderr)
        print(f"  to fix          : remove or rename {png_path}, then re-run", file=sys.stderr)
        print("                    .venv/bin/python .scratch/3369-haul/verify.py", file=sys.stderr)
        return 1
    # R29 (r15): a missing system library used to surface as ~40 lines of ctypes traceback ending in
    # "undefined symbol: rsvg_handle_new_from_data", which says nothing to a person about what to
    # install or what to run next. The failure itself is unchanged -- no PNG, exit non-zero -- and the
    # underlying exception is still printed; only the block above it is new.
    try:
        raster(svg, png_path, W.PAPER_W, W.PAPER_H)
    except Exception as exc:
        # R30 (r15): classify by what actually failed. Only a library-loading error may be described as
        # a missing dependency; anything else (an unwritable path, a bad SVG) is reported as itself.
        # The first version of this block called every exception "librsvg is missing" and crashed with
        # IndexError when the exception had no message text. Both are fixed here; the message is never
        # formatted from a required non-empty string.
        text = str(exc)
        missing_lib = "undefined symbol" in text or "cannot open shared object" in text
        forced = bool(os.environ.get("HAUL_FORCE_NO_RASTERISER"))
        print("", file=sys.stderr)
        if missing_lib:
            symbol = text.rsplit("undefined symbol:", 1)[-1].strip() if "undefined symbol:" in text else ""
            print("build-haul.py: CANNOT MAKE THE PNG -- the system library librsvg-2 (which needs cairo)",
                  file=sys.stderr)
            print("is not available to this Python. The SVG was written; no PNG was made.", file=sys.stderr)
            print(f"  what went wrong : librsvg's C function `{symbol}` is not in the loaded library"
                  if symbol else "  what went wrong : a shared library could not be loaded",
                  file=sys.stderr)
            print("  whose problem   : this machine, not the drawing. Nothing is wrong with the source.",
                  file=sys.stderr)
            print("  to fix          : install librsvg2 and cairo, e.g.", file=sys.stderr)
            print("                    sudo apt install librsvg2-2 libcairo2   (Debian/Ubuntu)",
                  file=sys.stderr)
            print("                    sudo dnf install librsvg2 cairo          (Fedora)", file=sys.stderr)
        else:
            # Not a dependency problem. State only what is known: no PNG was written, and this is the
            # error. No guessed cause, and no dependency advice.
            print(f"build-haul.py: NO PNG WAS WRITTEN. The SVG is at {svg_path};", file=sys.stderr)
            print(f"there is no file at {png_path}.", file=sys.stderr)
            print(f"  the error was   : {type(exc).__name__}: {text.strip() or '(the error had no message)'}",
                  file=sys.stderr)
        print(f"  written so far  : {svg_path}", file=sys.stderr)
        print("  then re-run     : .venv/bin/python .scratch/3369-haul/verify.py", file=sys.stderr)
        if forced:
            print("  note            : HAUL_FORCE_NO_RASTERISER is set, so a missing-library failure",
                  file=sys.stderr)
            print("                    here is EXPECTED -- verify.py's negative control, run 3 of 3.",
                  file=sys.stderr)
        raise
    report = dict(title=TITLE, pieces=len(cel.log), faces=len(cel.faces), visible_paths=paths,
                  paper=[W.PAPER_W, W.PAPER_H],
                  svg_sha256=hashlib.sha256(svg_path.read_bytes()).hexdigest(),
                  svg_bytes=svg_path.stat().st_size,
                  png_sha256=hashlib.sha256(png_path.read_bytes()).hexdigest(),
                  rasteriser="librsvg-2 via cairo (no browser on this host)", reads_images=False,
                  contact=contacts(a_arms, b_arms))
    (out / "build-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf8")
    print(json.dumps({k: report[k] for k in ("pieces", "faces", "visible_paths", "svg_sha256",
                                             "png_sha256")}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
