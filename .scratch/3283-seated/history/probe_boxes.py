"""Report every piece's paper-space bounding box, largest extent first.

A cel drawing fails loudly when one outline has a bad station: the piece becomes a wedge that
crosses the whole frame. This prints the boxes so that failure is a number, not a squint.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in (str(ROOT), str(HERE), str(ROOT / ".scratch" / "3279-original")):
    if p not in sys.path:
        sys.path.insert(0, p)

import build  # noqa: E402
from seated import world as W  # noqa: E402


def main():
    cel, _arms = build.assemble("full")
    boxes = {}
    for tri, _fill, name in cel.faces:
        xs = [p[0] for p in tri]
        ys = [p[1] for p in tri]
        b = boxes.setdefault(name, [min(xs), min(ys), max(xs), max(ys)])
        b[0], b[1] = min(b[0], min(xs)), min(b[1], min(ys))
        b[2], b[3] = max(b[2], max(xs)), max(b[3], max(ys))
    rows = sorted(boxes.items(), key=lambda kv: -(kv[1][2] - kv[1][0]) * (kv[1][3] - kv[1][1]))
    print(f"{'piece':22s} {'x0':>7s} {'y0':>7s} {'x1':>7s} {'y1':>7s}  size")
    for name, b in rows:
        print(f"{name:22s} {b[0]:7.1f} {b[1]:7.1f} {b[2]:7.1f} {b[3]:7.1f}  "
              f"{b[2] - b[0]:6.0f}x{b[3] - b[1]:<6.0f}")
    tall = [n for n, b in boxes.items() if b[3] - b[1] > W.PAPER_H * 0.8 and b[2] - b[0] < 60]
    print("\ntall and thin (suspicious):", tall)
    print("paper", W.PAPER_W, W.PAPER_H)


if __name__ == "__main__":
    main()
