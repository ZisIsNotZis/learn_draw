"""Why does separating one contact never reach a single picture? (zero browser)

The sweep moved `nut` along the contact normal to 0.5 model units -- one whole depth
unit, 328 px of picture change -- and the 10 key orders still produced 5 distinct
pictures. Either other contacts are still flipping, or separating one contact creates
new ones. This lists, at several offsets, every uniform-coplanar pair that survives, so
the residual class count has a named cause instead of a guess.

usage: .venv/bin/python .scratch/4503-gauge-boundary/measure_contacts.py
"""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gauge  # noqa: E402
from measure_depth_gap import class_count, shifted  # noqa: E402


def surviving(spec, tol=1e-9):
    """Uniform-coplanar cross-part face pairs: {part_a|part_b: area} summed per pair."""
    out = {}
    for tag_a, tag_b, _lo, hi, area in gauge.face_pairs(spec):
        if hi > tol:
            continue
        key = "|".join(sorted((gauge.part_of(tag_a), gauge.part_of(tag_b))))
        out[key] = out.get(key, 0.0) + area
    return out


def main():
    for label, path in (("shipped", gauge.SHIPPED), ("candidate", gauge.CANDIDATE)):
        spec = gauge.load(path)
        part, _ = gauge.moved_part(spec)
        print(f"\n{'=' * 76}\n{label}: moving `{part}` along x+\n{'=' * 76}")
        for amount in (0.0, 1e-4, 1e-2, 0.1, 0.5):
            moved = shifted(spec, part, "x", amount)
            n, _ = class_count(moved)
            surv = surviving(moved)
            shown = ", ".join(f"{k} {v:.0f}px" for k, v in sorted(surv.items())) or "none"
            print(f"  x+{amount:<7g} classes={n}  surviving uniform-coplanar: {shown}")

        print("\n  single-part probes at 0.02 model units (baseline 5 classes):")
        for name in spec["parts"]:
            for axis in ("x", "y", "z"):
                for sg in (+1, -1):
                    n, _ = class_count(shifted(spec, name, axis, sg * 0.02))
                    if n < 5:
                        print(f"    {name:8s} {axis}{'+' if sg > 0 else '-'}  classes={n}")

        print("\n  'separate every surviving pair' probe (greedy, 3 rounds):")
        cur = copy.deepcopy(spec)
        for rnd in range(3):
            pairs = surviving(cur)
            if not pairs:
                break
            before = len(pairs)
            for key in pairs:
                _a, b = key.split("|")
                done = False
                for axis in ("x", "y", "z"):
                    if done:
                        break
                    for sg in (+1, -1):
                        trial = shifted(cur, b, axis, sg * 2e-3)
                        if len(surviving(trial)) < before:
                            cur = trial
                            done = True
                            break
            after = len(surviving(cur))
            print(f"    round {rnd + 1}: contacts {before} -> {after}")
            if after == before:
                print("    greedy step found no separating move; stopping")
                break
        n, _ = class_count(cur)
        cost = max(int((gauge.picture(s) ^ gauge.picture(spec)).sum())
                   for _n, s in gauge.variants(cur))
        print(f"    after: classes={n}  cost={cost} px")


if __name__ == "__main__":
    main()
