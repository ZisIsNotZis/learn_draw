"""Gate 1 (PREREGISTRATION section 3): the assembly must be ONE connected body of pixels.

Why a pixel gate and not a geometry assertion: in #4429 the source geometry was right,
nine assertions passed, and the rendered drawing still showed four separate grey blocks.
The reader judges pixels, so the gate measures pixels.

Mask definition, and why it is "not background" rather than "is one of the box fills":
two boxes with different fills meet on an antialiased seam that is neither colour, so an
exact-fill mask splits every part pair into separate components -- an instrument artefact,
not a drawing defect. Classifying as "object" every pixel further than THRESH from the
background colour keeps differently-coloured touching parts connected, while a real gap
still shows pure background and stays separate.

Resolution limit, stated rather than hidden: a gap narrower than about 1 px, whose
pixels are all blends of object and background, can be bridged by this mask. The negative
control uses a >= 6 px gap, which is well outside that limit.

Exit 0 only when there is exactly one component of at least MIN_PX pixels.

usage: one_body.py IMAGE.png --bg '#e9edef' [--expect N]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

MIN_PX = 200
# Deliberately tight. A loose threshold sounds safer but is worse: the light-grey shaft
# tone sits only 25.7 units from this background, so THRESH=30 erased the shaft and left
# the gate "passing" on a canvas-wide mask. Object = anything that is not the background.
THRESH = 6.0


def rgb(text):
    return np.array([int(text[i:i + 2], 16) for i in (1, 3, 5)], float)


def object_mask(image, bg):
    im = np.asarray(Image.open(image).convert("RGB")).astype(float)
    dist = np.sqrt(((im - rgb(bg)) ** 2).sum(axis=2))
    return dist > THRESH


def components(mask):
    h, w = mask.shape
    seen = np.zeros_like(mask, bool)
    out = []
    for y0, x0 in zip(*np.nonzero(mask)):
        if seen[y0, x0]:
            continue
        stack = [(y0, x0)]
        seen[y0, x0] = True
        xs, ys, n = [], [], 0
        while stack:
            y, x = stack.pop()
            n += 1
            xs.append(x); ys.append(y)
            for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    stack.append((ny, nx))
        out.append((n, min(xs), max(xs), min(ys), max(ys)))
    out.sort(reverse=True)
    return out


def main(argv):
    image = Path(argv[0])
    bg = argv[argv.index("--bg") + 1] if "--bg" in argv else "#e9edef"
    expect = int(argv[argv.index("--expect") + 1]) if "--expect" in argv else 1
    mask = object_mask(image, bg)
    comps = components(mask)
    big = [c for c in comps if c[0] >= MIN_PX]
    print(f"image {image.name} {mask.shape[1]}x{mask.shape[0]}, bg {bg}, "
          f"{int(mask.sum())} object px (> {THRESH:g} from bg)")
    for n, x0, x1, y0, y1 in comps[:10]:
        print(f"  {'BODY' if n >= MIN_PX else 'crumb'} {n:6d} px  x[{x0},{x1}] y[{y0},{y1}]")
    if len(big) > 1:
        a, b = big[0], big[1]
        print(f"  largest two: x[{a[1]},{a[2]}] y[{a[3]},{a[4]}] and "
              f"x[{b[1]},{b[2]}] y[{b[3]},{b[4]}]")
    ok = len(big) == expect
    print(("PASS " if ok else "FAIL ") +
          f"{len(big)} connected body/bodies of >= {MIN_PX} px (expected {expect})"
          + ("" if ok else " -- pieces that never touch cannot be read as one construction"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
