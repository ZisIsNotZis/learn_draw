#!/usr/bin/env python3
"""A limb that actually bends: the shared fix for the "cape" defect on both figures.

Why this file exists
--------------------
`cel.taper(spine, widths)` walks a polyline and offsets each station along its LOCAL normal. That is
exact for a straight run and right for a gentle curve. At a real joint it is not: the two runs meet at
an angle, each run's side points are offset along its own normal, and the two inner side points end up
`2*w*tan(θ/2)` apart. At B's 113° elbow with w = 4.0 cm that is 9.6 cm = 25 px of extra filled width
on top of the 21 px nominal. `smooth()` then rounds that notch away instead of opening it.

Measured on the delivered frame: B's near sleeve is 73 px across the elbow where the nominal half
width of 4.0 cm is 21 px. Two of three cold readers called it "a cone larger than the head". A's arm
has the same construction and the same overshoot; it is less visible only because it is drawn over
A's own coat and shares its colour.

The fix is the standard one for a thick polyline: fillet the SPINE at each joint, then offset. With
the spine turning gradually, every station's normal differs from the next by a few degrees, so no
two side lines cross and the width stays nominal through the whole bend. That is the test.

    limb(spine, widths, radius=7.0, steps=5) -> points for cel.piece()

`radius` is the fillet's radius on the centre line, in cm; 7.0 is about one upper-arm radius, which
is what an elbow actually looks like. `steps` is the number of spine samples on the arc: 5 samples
over a 67° turn is 17° per facet, below the 1.5 px ink width at 2.6 px/cm.
"""
import math


def _lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def _fillet(spine, radius=7.0, steps=5):
    """Densify the spine, replacing each interior corner with a circular arc of `radius`.

    Returns a list of (point, arclength) pairs, because the widths are given per ORIGINAL station and
    have to be interpolated along the new, longer polyline.
    """
    pts = [tuple(float(v) for v in p) for p in spine]
    if len(pts) < 3 or radius <= 0:
        out, s, total = [], 0.0, 0.0
        for i, p in enumerate(pts):
            if i:
                total += math.dist(pts[i - 1], p)
            out.append((p, total))
        return out

    out = [(pts[0], 0.0)]
    walked = 0.0
    for i in range(1, len(pts) - 1):
        a, b, c = pts[i - 1], pts[i], pts[i + 1]
        la, lc = math.dist(a, b), math.dist(b, c)
        if la < 1e-9 or lc < 1e-9:
            continue
        din = ((b[0] - a[0]) / la, (b[1] - a[1]) / la)
        dout = ((c[0] - b[0]) / lc, (c[1] - b[1]) / lc)
        cos_t = max(-1.0, min(1.0, din[0] * dout[0] + din[1] * dout[1]))
        theta = math.acos(cos_t)                     # the TURN angle, 0 = straight on
        if theta < math.radians(4.0):
            walked += la
            out.append((b, walked))
            continue
        # tangent length for a fillet of radius r on a turn of theta
        tan_len = radius * math.tan(theta / 2.0)
        tan_len = min(tan_len, 0.45 * la, 0.45 * lc)
        r_eff = tan_len / math.tan(theta / 2.0)
        p_in = (b[0] - din[0] * tan_len, b[1] - din[1] * tan_len)
        p_out = (b[0] + dout[0] * tan_len, b[1] + dout[1] * tan_len)

        walked += math.dist((out[-1][0]), p_in)
        out.append((p_in, walked))

        # the arc runs from p_in to p_out about `centre`
        bisec = (dout[0] - din[0], dout[1] - din[1])
        bl = math.hypot(*bisec) or 1.0
        bisec = (bisec[0] / bl, bisec[1] / bl)
        centre = (b[0] + bisec[0] * (r_eff / math.cos(theta / 2.0)),
                  b[1] + bisec[1] * (r_eff / math.cos(theta / 2.0)))
        a0 = math.atan2(p_in[1] - centre[1], p_in[0] - centre[0])
        a1 = math.atan2(p_out[1] - centre[1], p_out[0] - centre[0])
        da = a1 - a0
        while da > math.pi:
            da -= 2 * math.pi
        while da < -math.pi:
            da += 2 * math.pi
        prev = out[-1][0]
        for k in range(1, steps + 1):
            ang = a0 + da * k / steps
            p = (centre[0] + r_eff * math.cos(ang), centre[1] + r_eff * math.sin(ang))
            walked += math.dist(prev, p)
            out.append((p, walked))
            prev = p

    walked += math.dist(out[-1][0], pts[-1])
    out.append((pts[-1], walked))
    return out


def _widths_at(stations, widths):
    """Linear interpolation of the per-station widths onto the filleted spine's arclengths.

    The original stations' arclengths are recomputed on the ORIGINAL polyline, so a fillet's extra
    samples take a width between their two neighbours' — the same width profile, sampled finer.
    """
    return [float(w) for w in widths], stations


def limb(spine, widths, radius=7.0, steps=5, cap_start=0.7, cap_end=0.7):
    """Spine + per-original-station half-widths -> a closed outline with round joints and round ends."""
    from haul.cel import taper

    pts = [tuple(float(v) for v in p) for p in spine]
    # arclength of the original stations
    orig_s, total = [], 0.0
    for i, p in enumerate(pts):
        if i:
            total += math.dist(pts[i - 1], p)
        orig_s.append(total)

    filleted = _fillet(pts, radius=radius, steps=steps)
    fil_s = [s for _, s in filleted]

    interp = []
    for s in fil_s:
        # clamp to the original span, then find the bracketing pair
        if s <= orig_s[0]:
            interp.append(float(widths[0]))
            continue
        if s >= orig_s[-1]:
            interp.append(float(widths[-1]))
            continue
        for i in range(1, len(orig_s)):
            if s <= orig_s[i]:
                span = orig_s[i] - orig_s[i - 1] or 1.0
                t = (s - orig_s[i - 1]) / span
                interp.append(float(widths[i - 1]) + (float(widths[i]) - float(widths[i - 1])) * t)
                break

    return taper([p for p, _ in filleted], interp, cap_start, cap_end)
