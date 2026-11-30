"""#4482 re-measure with the file's own key order.

measure_prediction.render() writes its working YAML with `yaml.safe_dump(sort_keys=True)`, which
reorders `parts`. Reordering changes which of two touching boxes the depth solver emits first, and
that changes pixels (measured: 698 px, max channel diff 58). The delivered artifact is built from
the file as written, so the measurement must serialize the same way. Only `render` is replaced;
the measuring logic is the committed module's, unchanged.

usage: measure_shipped.py <workdir>
"""
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import measure_candidate as mc  # noqa: E402
import measure_prediction as mp  # noqa: E402

PY = sys.executable


def render_in_order(work, tag, spec):
    yml, svg, png = work / f"{tag}.yaml", work / f"{tag}.svg", work / f"{tag}.png"
    yml.write_text(yaml.safe_dump(spec, sort_keys=False), encoding="utf-8")
    subprocess.run([PY, str(mp.REPO / "scripts/draw.py"), "assemble", str(yml), "-o", str(svg)],
                   cwd=mp.REPO, check=True, capture_output=True)
    subprocess.run([PY, str(mp.REPO / "scripts/draw.py"), "render", str(svg), "--size", "720x400",
                    "-o", str(png)], cwd=mp.REPO, check=True, capture_output=True)
    return mp.np.asarray(mp.Image.open(png).convert("RGB")).astype(int)


def main():
    mp.render = render_in_order
    work = Path(sys.argv[1])
    work.mkdir(parents=True, exist_ok=True)
    base = yaml.safe_load((mp.PKG / "art/keeper.yaml").read_text(encoding="utf-8"))
    print("=== baseline (delivered keeper.yaml, file order) ===")
    mc.admissible(base, "baseline")
    mp.report(work, base, "baseline")
    print()
    print("=== candidate (art/keeper2.yaml, file order) ===")
    cand = yaml.safe_load((Path(__file__).resolve().parent / "art/keeper2.yaml").read_text(encoding="utf-8"))
    mc.admissible(cand, "candidate")
    mp.report(work, cand, "candidate")
    print()
    neg = mc.negative(base)
    print("=== negative control N1 (file order) ===")
    mc.admissible(neg, "negative")
    mp.report(work, neg, "negative")


if __name__ == "__main__":
    main()
