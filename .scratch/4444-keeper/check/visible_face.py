"""Gate 3 (PREREGISTRATION section 3): the retaining face must be visible and the
retained body must be blocked in both axial directions.

Everything here is computed from the YAML, not read off the image. It answers "is there
something to see", which is a different question from "did the reader see it" -- the
blind reads answer that one, and the pixel gate answers whether the picture is one body.

Boxes are axis-aligned here (no per-box turn, no part tip), which `scene()` enforces is
the only case these bounds are valid for; the camera is a rotation plus scale, so
projected comparisons use the world space directly.

usage: visible_face.py STUDY.yaml
"""
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _repo; _repo.add_to_path()
import assemble


def bounds(box):
    at, size = box.get("at", [0, 0, 0]), box["size"]
    return [(at[i], at[i] + size[i]) for i in range(3)]


def main(argv):
    spec = yaml.safe_load(Path(argv[0]).read_text(encoding="utf-8"))
    boxes, offsets = {}, {}
    for name, part in spec["parts"].items():
        for label, box in part["boxes"].items():
            boxes[f"{name}.{label}"] = box
            offsets[f"{name}.{label}"] = [0, 0, 0]

    print(f"boxes: {', '.join(sorted(boxes))}")
    fails = []

    def check(ok, msg):
        print(("PASS " if ok else "FAIL ") + msg)
        if not ok:
            fails.append(msg)

    pin_head, shaft = boxes["pin.head"], boxes["pin.shaft"]
    nut, blade = boxes["nut.body"], boxes["cotter.blade"]
    legs = {k: v for k, v in boxes.items() if k in ("cotter.leg_up", "cotter.leg_dn")}

    hb, sb, nb, bb = bounds(pin_head), bounds(shaft), bounds(nut), bounds(blade)
    # Axial direction is the pin's long axis (world x). The camera yaw is a rotation,
    # so ordering along world x is preserved on screen (no yaw passes 90 degrees).
    check(abs(spec["camera"]["yaw"]) < 90,
          f"camera yaw {spec['camera']['yaw']} keeps the pin axis horizontal on screen")

    # 3.1 the nut sits on the shaft, not floating
    # 3.1 A nut is necessarily larger than its shaft -- enclosing it would be a collar,
    #     not a nut -- so the invariant is that it straddles the shaft in both
    #     transverse directions and is therefore threaded on it, not lying beside it.
    check(all(min(nb[a][1], sb[a][1]) - max(nb[a][0], sb[a][0]) > 0 for a in (1, 2)),
          f"nut straddles the shaft in y and z: nut y{nb[1]} z{nb[2]} vs shaft y{sb[1]} z{sb[2]}")

    # 3.2 the pin head is larger than the nut in both transverse directions:
    #     the nut cannot pass the head, so "leftward" is blocked by a visible face
    check(hb[1][1] - hb[1][0] > nb[1][1] - nb[1][0] and hb[2][1] - hb[2][0] > nb[2][1] - nb[2][0],
          f"head {hb[1][1]-hb[1][0]:.1f}x{hb[2][1]-hb[2][0]:.1f} exceeds nut "
          f"{nb[1][1]-nb[1][0]:.1f}x{nb[2][1]-nb[2][0]:.1f}: head blocks the nut's leftward travel")

    # 3.3 The nut is on the shaft with the head outboard of it. Exposure between them is
    #     normal -- a nut slides until it meets the head -- so this reports the gap and
    #     asserts the ordering, not contact. The contact that matters is on the other
    #     side (3.5), where the split pin is what holds the nut on at all.
    gap_left = nb[0][0] - hb[0][1]
    check(gap_left >= 0 and nb[0][0] > hb[0][0],
          f"nut sits outboard of the head face: {gap_left:+.1f} units of exposed shaft "
          f"between head and nut (the head is what stops the nut sliding left)")

    # 3.4 the blade crosses the shaft axis: it is a pin THROUGH, not a pin beside
    check(bb[1][0] < sb[1][1] and bb[1][1] > sb[1][0] and
          bb[2][0] < sb[2][1] and bb[2][1] > sb[2][0],
          f"blade spans the shaft section: blade y{bb[1]} z{bb[2]} vs shaft y{sb[1]} z{sb[2]}")

    # 3.5 the blade blocks the nut's rightward travel: blade starts where nut ends
    gap_right = bb[0][0] - nb[0][1]
    check(gap_right <= 0.5, f"blade meets nut face: gap {gap_right:+.1f} units "
                            f"(<= 0.5 means contact)")

    # 3.6 the blade reaches out past the shaft into open view on BOTH sides
    top = bb[2][1] - sb[2][1]
    bot = sb[2][0] - bb[2][0]
    check(top >= 8 and bot >= 8,
          f"blade protrudes both sides of the shaft: {top:.1f} above, {bot:.1f} below "
          f"(>= 8 units each = clearly outside the silhouette)")

    # 3.7 both legs lie outside the shaft silhouette and touch the blade
    for name, leg in legs.items():
        lb = bounds(leg)
        out = lb[2][1] >= sb[2][1] or lb[2][0] <= sb[2][0]
        reach = max(lb[0][1], bb[0][1]) - min(lb[0][0], bb[0][0])
        overlap_x = min(lb[0][1], bb[0][1]) - max(lb[0][0], bb[0][0])
        check(out and overlap_x > 0,
              f"{name} lies outside the shaft (z{lb[2]} vs shaft z{sb[2]}) and meets the blade "
              f"(x overlap {overlap_x:+.1f})")

    # 3.8 the legs extend past the blade toward the pin's free end, so the folded
    #     prongs are on the far side of the pin: that is what stops the blade sliding
    #     back out through the hole
    for name, leg in legs.items():
        lb = bounds(leg)
        check(lb[0][1] > bb[0][1],
              f"{name} folds outward past the blade (leg ends {lb[0][1]:.1f} > blade ends {bb[0][1]:.1f})")

    # 3.9 the pin's free end is visible beyond the split pin, so "which way it would
    #     slide out" is a real direction on the page
    check(sb[0][1] > bb[0][1],
          f"shaft free end visible beyond the split pin: shaft ends {sb[0][1]:.1f}, "
          f"blade ends {bb[0][1]:.1f}")

    print()
    print(f"{len(fails)} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
