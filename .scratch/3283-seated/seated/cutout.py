"""Cel pieces: a closed outline, one depth, a fill, one shade cell, and an ink backing.

Why this rather than lofted tubes. A tube around a limb is a volume read through a shaded surface,
and at this size that gives the plastic look of a low-poly render; the first six builds of this
drawing are exactly that failure and are kept in `r0..r5`. What reads as a drawing is the animation
method: each form is one closed silhouette, its interior is split into two or three cells by where
the light falls, and a piece's *depth* decides what it covers. Every edge a viewer sees is then a
silhouette, a light boundary, or a real occlusion — nothing is stroked, nothing is painted "on top".

The ink line is geometry too: each piece is backed by a slightly larger copy of itself in the line
colour at a marginally greater depth, so the visible contour is the backing showing round the edge.
That keeps the one rule of this project intact — the drawing contains no authored paint order.

`Cel` emits screen triangles with a depth per piece and hands them to
`scripts/vector_visibility.visible_regions`, which is where occlusion is decided.
"""
import math

import numpy as np

from . import world as W

# Paper-space light: key from the upper LEFT, because that is the side she faces and works at, so
# her face, hands and the cloth are lit and her back is in shadow. A piece's shade cell is the part
# of its outline on the side away from the key; the lit cell is the other side of the same line.
LIGHT_XY = np.array([-0.66, -0.75])
LIGHT_XY = LIGHT_XY / np.linalg.norm(LIGHT_XY)


def poly_area(pts):
    return 0.5 * sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))


def clip_halfplane(pts, normal, offset):
    """Keep the part of `pts` where `normal . p <= offset`."""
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
    return sum(pts) / len(pts)


def grow(pts, px):
    """Push every vertex out by `px` along its own outward normal: a real offset outline."""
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
        out.append(p + nrm * px)
    return out


class Cel:
    """Collects flat pieces as screen triangles with a depth, for the project's engine."""

    def __init__(self, ink_px=1.6):
        self.faces = []
        self.log = []
        self.ink_px = ink_px

    # -- public ---------------------------------------------------------------------------
    def piece(self, name, outline, depth, fill, shade=None, ink=None, light=None, band=0.10,
              ink_px=None, light_cell=None):
        """Add one cel: ink backing, fill, and one shade cell.

        `outline` is in profile centimetres; `band` is how far the shade line sits from the piece's
        centre, as a fraction of its half-extent along the light.
        """
        pts = [W.paper(*p) for p in outline]
        if len(pts) < 3 or abs(poly_area(pts)) < 6.0:
            return
        c = centroid(pts)
        if ink:
            # Behind the fill by a hair: a larger copy of the outline in the line colour, of which
            # only the ring round the edge stays visible. Emitted *in front* by mistake in the first
            # cel builds, it covered the fill completely and every mass showed as its line colour
            # (measured: the whole apron read 34,49,52 at seven probe points).
            self._fan(name, grow(pts, (ink_px or self.ink_px)), depth - 0.9, ink)
        self._fan(name, pts, depth, fill)
        l = LIGHT_XY if light is None else np.asarray(light, dtype=float)
        reach = max(abs(float(l @ (p - c))) for p in pts)
        if shade is not None:
            part = clip_halfplane(pts, l, float(l @ c) - band * reach)
            if len(part) >= 3 and abs(poly_area(part)) > 8.0:
                self._fan(name, part, depth + 0.12, shade)
        if light_cell is not None:
            # The lit cell is the *far* side of the same terminator, so the two cells meet on one
            # line and the mass has a lit plane and a turned-away plane with nothing between.
            part = clip_halfplane(pts, -l, -float(l @ c) - band * reach * 0.35)
            if len(part) >= 3 and abs(poly_area(part)) > 8.0:
                self._fan(name, part, depth + 0.18, light_cell)
        self.log.append((name, depth, round(abs(poly_area(pts)), 1)))

    def band(self, name, outer, inner, depth, fill, ink=None):
        """A ribbon between two polylines (a hem, a seam, a strap): a closed ring, one depth."""
        pts = [W.paper(*p) for p in list(outer) + list(reversed(list(inner)))]
        if len(pts) < 3 or abs(poly_area(pts)) < 4.0:
            return
        if ink:
            self._fan(name, grow(pts, 1.4), depth - 0.9, ink)
        self._fan(name, pts, depth, fill)
        self.log.append((name, depth, round(abs(poly_area(pts)), 1)))

    # -- internals ------------------------------------------------------------------------
    def _fan(self, name, pts, depth, fill):
        if len(pts) < 3:
            return
        c = centroid(pts)
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            if abs(poly_area([c, a, b])) < 0.35:
                continue
            self.faces.append((((c[0], c[1], depth), (a[0], a[1], depth), (b[0], b[1], depth)),
                               fill, name))


# ---- generators for the shapes this drawing uses ---------------------------------------
def arc(cx, cy, rx, ry, a0, a1, n=20):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def blob(centre, rx, ry, n=22, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        x, y = rx * math.cos(a), ry * math.sin(a)
        out.append((centre[0] + x * ca - y * sa, centre[1] + x * sa + y * ca))
    return out


def taper(spine, widths, cap_start=0.75, cap_end=0.75):
    """Outline around a spine of profile points, one half-width per station, rounded ends."""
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
    out = left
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
    """The outline as given: a slab or a machined part must keep its corners at picture size."""
    return [(float(p[0]), float(p[1])) for p in points]


def smooth(points, steps=5, closed=True):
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
