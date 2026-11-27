"""Does a hand SUPPORT the load, or lie on its face? hand_support.py REVDIR [REVDIR ...]

    .venv/bin/python probes/hand_support.py evidence/r13 evidence/r14

WHY THIS REPLACES `edge_seen.py` AS THE GRIP CRITERION FOR r14. `edge_seen.py` asks whether the
slab's lower edge stroke is cut by skin -- a hand hooked OVER the edge. r14 stops drawing that hand:
both carriers now hold the load from UNDERNEATH, fingertips on the side band and the palm hanging
past the object's outer silhouette. Against that construction `edge_seen` reads 100% "edge visible,
0 hook" at both grips, which is not a regression: the edge is not supposed to be cut any more. A
criterion that must return 0 on the picture the round was built for cannot judge that picture.

WHAT IT MEASURES. For every hand-sized skin component, in its own columns:
  on_face    skin with load colour above AND below it -- the "laid on the surface" signature every
             cold reader of r0-r13 described
  supported  skin with load colour above it and NO load below -- the object rests on the hand
  deepest_below  how far the hand's lowest pixel sits below the load's lowest pixel in that column

A supporting hand shows supported >> on_face and deepest_below > 0. A laid-on hand the reverse.
Both numbers are printed, so a picture that regresses prints its own evidence.

Skin is found by HUE, not by a hex list: the hand is drawn with a fill, a shade cell, an ink backing
and two lit thumb steps, and a hex list kept dropping the shaded half and splitting one hand in two.
Load tones are the slab's four fills plus its seam.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

LOAD = {(217, 211, 195), (206, 200, 185), (180, 174, 158), (189, 178, 148), (142, 135, 120)}


def skin_px(c):
    r, g, b = int(c[0]), int(c[1]), int(c[2])
    # warm, mid-value, red-dominant: the hand tones. Boots, trousers, coats and the wall are cool or
    # much darker; the load is far too bright.
    return (r > 85) and (r < 200) and (r - b) > 28 and (g - b) > 12 and (r - g) > 18


def analyse(path):
    img = np.asarray(Image.open(path).convert("RGB")).astype(int)
    h, w, _ = img.shape
    skin = np.zeros((h, w), bool)
    load = np.zeros((h, w), bool)
    for y in range(h):
        row = img[y]
        for x in range(w):
            skin[y, x] = skin_px(row[x])
            load[y, x] = tuple(row[x]) in LOAD
    seen = np.zeros_like(skin)
    out = []
    for y0 in range(h):
        for x0 in range(w):
            if not (skin[y0, x0] and not seen[y0, x0]):
                continue
            stack, cells = [(x0, y0)], []
            seen[y0, x0] = True
            while stack:
                cx, cy = stack.pop()
                cells.append((cx, cy))
                for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                    if 0 <= nx < w and 0 <= ny < h and skin[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        stack.append((nx, ny))
            if len(cells) < 80:
                continue
            xs = [c[0] for c in cells]
            ys = [c[1] for c in cells]
            on_face = supported = 0
            for (cx, cy) in cells:
                up = bool(load[max(0, cy - 40):cy, cx].any())
                dn = bool(load[cy + 1:min(h, cy + 40), cx].any())
                if up and dn:
                    on_face += 1
                elif up and not dn:
                    supported += 1
            below = []
            for cx in set(xs):
                col = np.nonzero(load[max(0, min(ys) - 90):min(h, max(ys) + 90), cx])[0]
                if not len(col):
                    continue
                low_load = col.max() + max(0, min(ys) - 90)
                low_skin = max(c[1] for c in cells if c[0] == cx)
                below.append(low_skin - low_load)
            out.append(dict(x=(min(xs), max(xs)), y=(min(ys), max(ys)), n=len(cells),
                            on_face=on_face, supported=supported,
                            below=max(below) if below else 0))
    return out


def main(args):
    if not args:
        print(__doc__)
        return 2
    for a in args:
        p = Path(a)
        png = p / "artwork.png" if p.is_dir() else p
        print(f"== {png}")
        hands = analyse(png)
        # A HAND is a warm component with load above it somewhere. B's face and the hands of a figure
        # standing clear of the slab are the same skin tone, and without this filter they print as
        # "ambiguous hands" and bury the two numbers that matter.
        hands = [c for c in hands if c["on_face"] + c["supported"] > 0]
        if not hands:
            print("   no hand-sized skin component under the load")
        for c in hands:
            # r13 is not "ambiguous": both numbers are large because the hook puts skin on the face AND
            # past the edge. Say that, so the r13 -> r14 change is legible in the printout.
            if c["on_face"] and c["supported"]:
                verdict = "BOTH: on the face and past the edge (the hook)"
            elif c["supported"] > c["on_face"]:
                verdict = "UNDER the load (supported, nothing on the face)"
            else:
                verdict = "ON the face (no skin past the silhouette)"
            print(f"  hand x{c['x'][0]}-{c['x'][1]} y{c['y'][0]}-{c['y'][1]} n={c['n']:4d} "
                  f"on_face={c['on_face']:4d} supported={c['supported']:4d} "
                  f"deepest_below={c['below']:+d} px  -> {verdict}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
