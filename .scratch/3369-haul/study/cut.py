"""The scene's own pipeline, cut down: closed outline -> fan at one depth -> depth engine -> SVG.

Copied in shape from haul/cel.py and vendor/, not imported from it, so the study can be built and
judged without the 2,000-line slice and cannot drift with it. The one rule that is deliberately
identical: a piece's `ink` backing is the SAME outline grown by 1.5 px at depth - 0.9, so an outline
is a shape the engine can cut, never a stroke.
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "vendor"))
sys.path.insert(0, str(HERE.parent / "scripts"))

from plane import paper  # noqa: E402
from vector_visibility import visible_regions  # noqa: E402


def poly_area(pts):
    return 0.5 * sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))


def centroid(pts):
    return sum((np.asarray(p, dtype=float) for p in pts)) / len(pts)


def grow(pts, px):
    """Offset a closed polygon outward by px, with the miter clamped (cel.grow, same formula)."""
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
        scale = min(1.0, 3.0 * px / max(float(np.linalg.norm(nrm * px)), 1e-9))
        out.append(p + nrm * px * scale)
    return out


def smooth(points, steps=3, closed=True):
    pts = [np.asarray(p, dtype=float) for p in points]
    n = len(pts)
    out = []
    span = n if closed else n - 1
    for i in range(span):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i % n], pts[(i + 1) % n], pts[(i + 2) % n]
        for k in range(steps):
            t = k / steps
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t
                              + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    if not closed:
        out.append(pts[-1])
    return [(float(p[0]), float(p[1])) for p in out]


def blob(centre, rx, ry, n=20, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    return [(centre[0] + rx * math.cos(2 * math.pi * i / n) * ca
             - ry * math.sin(2 * math.pi * i / n) * sa,
             centre[1] + rx * math.cos(2 * math.pi * i / n) * sa
             + ry * math.sin(2 * math.pi * i / n) * ca) for i in range(n)]


class Cel:
    def __init__(self, ink_px=1.5):
        self.faces = []
        self.ink_px = ink_px
        self.log = []

    def piece(self, name, outline, depth, fill, shade=None, ink=None):
        pts = [np.array(paper(*p), dtype=float) for p in outline]
        if len(pts) < 3 or abs(poly_area(pts)) < 4.0:
            return
        if ink:
            self._fan(name, grow(pts, self.ink_px), depth - 0.9, ink)
        self._fan(name, pts, depth, fill)
        if shade is not None:
            c = centroid(pts)
            lx, ly = -0.66, -0.75
            reach = max(abs(lx * (p[0] - c[0]) + ly * (p[1] - c[1])) for p in pts)
            part = _clip(pts, (lx, ly), lx * c[0] + ly * c[1] - 0.10 * reach)
            if len(part) >= 3 and abs(poly_area(part)) > 6.0:
                self._fan(name, part, depth + 0.12, shade)
        self.log.append((name, depth, round(abs(poly_area(pts)), 1)))

    def _fan(self, name, pts, depth, fill):
        c = centroid(pts)
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            if abs(poly_area([c, a, b])) < 0.30:
                continue
            self.faces.append((((float(c[0]), float(c[1]), depth),
                                (float(a[0]), float(a[1]), depth),
                                (float(b[0]), float(b[1]), depth)), fill, name))

    def svg(self, background):
        parts, seen = [], 0
        for path, colour, part in visible_regions(self.faces):
            seen += 1
            parts.append(f'<path fill="{colour}" d="{path}" data-part="{part}"/>')
        import plane
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{plane.PAPER_W}" '
                f'height="{plane.PAPER_H}" viewBox="0 0 {plane.PAPER_W} {plane.PAPER_H}">'
                f'<rect width="100%" height="100%" fill="{background}"/>{"".join(parts)}</svg>',
                seen)


def _clip(pts, normal, offset):
    n = np.asarray(normal, dtype=float)
    out = []
    for a, b in zip(pts, pts[1:] + pts[:1]):
        fa, fb = float(n @ a) - offset, float(n @ b) - offset
        if fa <= 0:
            out.append(a)
        if (fa < 0) != (fb < 0):
            out.append(a + (b - a) * (fa / (fa - fb)))
    return out
