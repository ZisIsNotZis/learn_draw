"""How many distinct PICTURES do the key orders produce? (SVG layer, zero browser)

An earlier draft of RESULT.md 8.1 said "8 distinct SVG, 2 distinct pictures". The second
half was not measured -- it was inferred from a few pairwise deltas, and the deltas quoted
(51 px for four orders) did not match the log (cotter-reversed is 29 px). This script
measures the equivalence classes directly instead of inferring them.

Union of ALL parts at 1x. Two orders are the same picture iff their masks are identical.
"""
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from measure_order import REPO, SHIPPED, CANDIDATE, assemble, parse_paths, raster, variants  # noqa: E402


def masks(src):
    out = []
    for name, spec in variants(src):
        by = parse_paths(assemble.compile_svg(spec))
        out.append((name, raster(sum(by.values(), []))))
    return out


def main():
    for path, label in ((SHIPPED, "SHIPPED keeper"), (CANDIDATE, "CANDIDATE keeper2")):
        src = yaml.safe_load(path.read_text(encoding="utf-8"))
        ms = masks(src)
        classes = []
        for name, m in ms:
            for rep, members in classes:
                if (m ^ rep).sum() == 0:
                    members.append(name)
                    break
            else:
                classes.append((m, [name]))
        print(f"\n{'='*70}\n{label}\n{'='*70}")
        print(f"  orders: {len(ms)}   distinct pictures: {len(classes)}")
        for i, (rep, members) in enumerate(classes, 1):
            print(f"    picture {i} ({len(members)} orders): {', '.join(members)}")
        ref = ms[0][1]
        print("  delta vs file order:")
        for name, m in ms:
            print(f"    {name:22s} {int((ref ^ m).sum()):4d} px")


if __name__ == "__main__":
    main()
