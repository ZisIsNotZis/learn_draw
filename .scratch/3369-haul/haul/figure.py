"""The two figures and the chair, as cel pieces.

Every outline is a relation of the joints in `world.py` plus a width per station.
"""
import math

import numpy as np

from . import swatch as P
from . import world as W
from .cel import blob, smooth, taper


def _chan(v):
    """One channel, rounded to an int inside 0..255.

    R17: `shade()` used to map `v + (255-v)*(k-1)` without clamping, so a bright request crossed
    255 and the three channels concatenated into a nine-digit string. `shade("#3c3a36", 2.1)`
    returned "#112112113"; every `rail-top` on this picture was drawn with it, librsvg dropped the
    invalid fill, and the handrail's lit edge — the one high-contrast line that makes the rail read
    — rendered as pure black (bbox x 304-389, y 374-452 on r5). The clamp is the fix, and it is at
    the source so no future caller can emit an out-of-range colour either.
    """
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


def _limb(cel, name, spine, widths, depth, fill, steps=3):
    cel.piece(name, smooth(taper(spine, widths), steps), depth, fill, ink=ink(fill))
