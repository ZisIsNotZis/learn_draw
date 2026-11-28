"""Small helpers: colour derived from one material, and the elbow solver.

Both are ported from the published slice (`haul/figure.py`). The `_chan` clamp is the published fix
for a brightened colour crossing 255: without it `"#%02x%02x%02x"` formats a nine-digit string,
librsvg drops the fill and the piece renders black. The clamp lives at the source so no call site can
emit an out-of-range colour.

`elbow` is the one solvable joint in the picture. It raises rather than stretching: the doorway
slice's FRICTION puts "never stretch a limb to fit a number" at the top, and the published slice
measured that its guardrail never fired because every grip was slack by 10-38 cm. Here the forearms
are the three longest limbs on the paper, so the solver is doing real work and its failure is a
design error worth seeing.
"""
import math

import numpy as np


def _chan(v):
    return max(0, min(255, int(round(v))))


def ink(code, k=0.42):
    c = tuple(int(code[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % tuple(_chan(v * k) for v in c)


def shade(code, k):
    c = tuple(int(code[i:i + 2], 16) for i in (1, 3, 5))
    if k <= 1.0:
        return "#%02x%02x%02x" % tuple(_chan(v * k) for v in c)
    return "#%02x%02x%02x" % tuple(_chan(v + (255 - v) * (k - 1.0)) for v in c)


def toward(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def elbow(root, hand, pole, upper, fore):
    """The elbow of a two-bone chain, or an exception.

    `pole` says which side the joint bulges towards (an elbow bends away from its own body).
    Raises ValueError with both numbers when the target is out of reach or inside the dead zone —
    a raised error here is a drawing error, not something to paper over with a longer arm.
    """
    r = np.array(root, dtype=float)
    h = np.array(hand, dtype=float)
    chord = h - r
    span = float(np.linalg.norm(chord))
    if span > upper + fore - 1e-6 or span < abs(upper - fore) + 1e-6:
        raise ValueError(f"cannot reach: span {span:.2f} vs {upper:.1f} / {fore:.1f}")
    axis = chord / span
    base = r + axis * ((upper * upper - fore * fore + span * span) / (2 * span))
    height = math.sqrt(max(0.0, upper * upper - float(np.linalg.norm(base - r)) ** 2))
    out = np.array(pole, dtype=float) - base
    out = out - axis * float(out @ axis)
    if np.linalg.norm(out) < 1e-9:
        out = np.array([0.0, -1.0])
    return tuple(base + out / np.linalg.norm(out) * height)
