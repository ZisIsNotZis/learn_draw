"""Cel pieces: a closed outline, one depth, a fill, one shade cell, an ink backing.

Adapted from #3283 `seated/cutout.py` (same idea, rewritten small). Each piece is emitted as a fan
of triangles at one depth; `scripts/vector_visibility` decides which parts of which fan stay
visible. No stroke, no clip, no paint order.
"""
import math

import numpy as np

from . import world as W

LIGHT_XY = np.array([-0.66, -0.75])
LIGHT_XY = LIGHT_XY / np.linalg.norm(LIGHT_XY)


def poly_area(pts):
    return 0.5 * sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))


def clip_halfplane(pts, normal, offset):
    if len(pts) < 3:
        return []
    n = np.asarray(normal, dtype=float)
    out = []
    for a, b in zip(pts, pts[1:] + pts[:1]):
        fa, fb = float(n @ a) - offset, float(n @ b) - offset
        if fa <= 0:
            out.append(a)
        if (fa < 0) != (fb < 0):
            t = fa / (fa - fb)
            out.append(a + (b - a) * t)
    return out


def centroid(pts):
    return sum((np.asarray(p, dtype=float) for p in pts)) / len(pts)


def grow(pts, px):
    if px <= 0:
        return list(pts)
    c = centroid(pts)
    n = len(pts)
    out = []
    for i, p in enumerate(pts):
        a, b = pts[i - 1], pts[(i + 1) % n]
        ta = p - a
        tb = b - p
        ta = ta / (np.linalg.norm(ta) or 1.0)
        tb = tb / (np.linalg.norm(tb) or 1.0)
        nrm = np.array([-(ta[1] + tb[1]), ta[0] + tb[0]])
        ln = np.linalg.norm(nrm)
        if ln < 1e-6:
            d = p - c
            nrm = d / (np.linalg.norm(d) or 1.0)
        else:
            nrm = nrm / ln
            if nrm @ (p - c) < 0:
                nrm = -nrm
        # R17 (r6): an ink outline is this polygon grown by `px` along each vertex's miter normal.
        # Where two consecutive vertices sit a pixel or two apart — a rounded cap built from short
        # chords, or a bar smoothed into 8 near-duplicate points — the miter normal points almost
        # along the edge and its length goes as px / sin(θ/2), i.e. unbounded. Two hands drawn with
        # thin capsules therefore emitted two long tan streaks from the grips to the paper's edges,
        # a 0.6 cm finger producing a 600 px line. Clamping the offset to 3 * px keeps every corner
        # a corner and makes the ink width bounded by construction, for every piece in the picture.
        scale = min(1.0, 3.0 * px / max(float(np.linalg.norm(nrm * px)), 1e-9))
        out.append(p + nrm * px * scale)
    return out


class Cel:
    def __init__(self, ink_px=1.5):
        self.faces = []
        self.log = []
        self.ink_px = ink_px

    def piece(self, name, outline, depth, fill, shade=None, ink=None, band=0.10, ink_px=None):
        pts = [np.array(W.paper(*p), dtype=float) for p in outline]
        if len(pts) < 3 or abs(poly_area(pts)) < 6.0:
            return
        c = centroid(pts)
        if ink:
            self._fan(name, grow(pts, (ink_px or self.ink_px)), depth - 0.9, ink)
        self._fan(name, pts, depth, fill)
        if shade is not None:
            reach = max(abs(float(LIGHT_XY @ (p - c))) for p in pts)
            part = clip_halfplane(pts, LIGHT_XY, float(LIGHT_XY @ c) - band * reach)
            if len(part) >= 3 and abs(poly_area(part)) > 8.0:
                self._fan(name, part, depth + 0.12, shade)
        self.log.append((name, depth, round(abs(poly_area(pts)), 1)))

    def flat(self, name, outline, depth, fill):
        """A ground/plane piece with a flat depth (no ink, no shade cell): floors and walls."""
        pts = [np.array(W.paper(*p), dtype=float) for p in outline]
        if len(pts) < 3:
            return
        self._fan(name, pts, depth, fill)
        self.log.append((name, depth, round(abs(poly_area(pts)), 1)))

    def _fan(self, name, pts, depth, fill):
        if len(pts) < 3:
            return
        c = centroid(pts)
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            if abs(poly_area([c, a, b])) < 0.30:
                continue
            self.faces.append((((float(c[0]), float(c[1]), depth),
                                (float(a[0]), float(a[1]), depth),
                                (float(b[0]), float(b[1]), depth)), fill, name))


def arc(cx, cy, rx, ry, a0, a1, n=18):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def blob(centre, rx, ry, n=20, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        x, y = rx * math.cos(a), ry * math.sin(a)
        out.append((centre[0] + x * ca - y * sa, centre[1] + x * sa + y * ca))
    return out


def taper(spine, widths, cap_start=0.7, cap_end=0.7):
    spine = [np.asarray(p, dtype=float) for p in spine]
    left, right = [], []
    for i, p in enumerate(spine):
        a = spine[max(i - 1, 0)]
        b = spine[min(i + 1, len(spine) - 1)]
        t = b - a
        t = t / (np.linalg.norm(t) or 1.0)
        nrm = np.array([-t[1], t[0]])
        left.append(p + nrm * widths[i])
        right.append(p - nrm * widths[i])
    # NOT `out = left`: that aliases the side list into the output list, so each appended cap
    # point rewrote left[-1] and the next cap point grew from the one before it. Measured on the
    # load's end: the cap's radius ran 31.4 -> 36.9 -> 41.5 px instead of holding at 31.4, which is
    # a 10.1 px spike — the "pointed wing" at the slab's end that cold readers kept reporting.
    # Every limb, sleeve and finger goes through here, so the fix is at the source, not per shape.
    out = list(left)
    t_end = spine[-1] - spine[-2]
    t_end = t_end / (np.linalg.norm(t_end) or 1.0)
    for k in (1, 2, 3):
        a = math.pi / 2 * k / 4
        out.append(spine[-1] + (left[-1] - spine[-1]) * math.cos(a) + t_end * widths[-1] * cap_end * math.sin(a))
    out.append(spine[-1] + t_end * widths[-1] * cap_end)
    for k in (3, 2, 1):
        a = math.pi / 2 * k / 4
        out.append(spine[-1] + (right[-1] - spine[-1]) * math.cos(a) + t_end * widths[-1] * cap_end * math.sin(a))
    out += right[::-1]
    t_start = spine[0] - spine[1]
    t_start = t_start / (np.linalg.norm(t_start) or 1.0)
    for k in (1, 2, 3):
        a = math.pi / 2 * k / 4
        out.append(spine[0] + (right[0] - spine[0]) * math.cos(a) + t_start * widths[0] * cap_start * math.sin(a))
    out.append(spine[0] + t_start * widths[0] * cap_start)
    for k in (3, 2, 1):
        a = math.pi / 2 * k / 4
        out.append(spine[0] + (left[0] - spine[0]) * math.cos(a) + t_start * widths[0] * cap_start * math.sin(a))
    return [(float(p[0]), float(p[1])) for p in out]


def sharp(points):
    return [(float(p[0]), float(p[1])) for p in points]


def smooth(points, steps=4, closed=True):
    pts = [np.asarray(p, dtype=float) for p in points]
    n = len(pts)
    out = []
    span = n if closed else n - 1
    for i in range(span):
        p0 = pts[(i - 1) % n]
        p1 = pts[i % n]
        p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n]
        for k in range(steps):
            t = k / steps
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t
                              + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    if not closed:
        out.append(pts[-1])
    return [(float(p[0]), float(p[1])) for p in out]
