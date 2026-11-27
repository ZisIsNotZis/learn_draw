"""Shared builder for #3279: camera, depth, light zones, joint chains, raster.

Both plates import this. Neither plate owns projection, occlusion or the
joint solver, so identical rendering between the two is a property of the
code, not of a copied number.

Height h is world height above the ground plane; (u, v) is horizontal.
Depth = -u*sin(TURN) + v*cos(TURN), increasing toward the viewer.
"""
from pathlib import Path
import ctypes as C
from ctypes.util import find_library
import hashlib
import math
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'scripts'))  # the in-repo layout
if not (HERE.parent.parent / 'scripts' / 'vector_visibility.py').is_file():
    # Copied out of the repo: find the depth engine beside this file or on PYTHONPATH,
    # never pinned to one work disk. Fail loudly instead of a bare ImportError far later.
    sys.path.insert(0, str(HERE))
    if not any((Path(p) / 'vector_visibility.py').is_file() for p in sys.path if p):
        raise SystemExit('limb.py: vector_visibility.py is not beside this file nor on PYTHONPATH')
from vector_visibility import visible_regions  # noqa: E402

W, H = 960, 648
FRAME_W, FRAME_H = 640, 432
# The light is a low strip in screen terms (a beam from screen left, low on
# the set) that also has a depth edge, so a face turned in depth crosses it.
BEAM_FALL = .34
BEAM_DEPTH = .20
BEAM_LOW, BEAM_HIGH = 70, 208
# Camera: orthographic, origin at the frame centre-line, ground at FLOOR.
FLOOR = 373
ORIGIN = 326
TURN = math.radians(42)
# A little downward tilt: horizontal surfaces (pier top, cart bed, crate lid)
# must have screen area, otherwise a person could not be seen standing on one.
TILT = .30
U, V = np.array((1., 0.)), np.array((0., 1.))  # horizontal (u, v) axes
UX, VX, HX = np.array((1., 0., 0.)), np.array((0., 0., 1.)), np.array((0., 1., 0.))
LIGHT = np.array([-.57, .69, -.31])
LIGHT /= np.linalg.norm(LIGHT)
SAMPLES = 12


def project(point):
    """World (u, h, v) -> screen (x, y, depth)."""
    u, h, v = point
    return (ORIGIN + u*math.cos(TURN) + v*math.sin(TURN), FLOOR - h + TILT*v,
            -u*math.sin(TURN) + v*math.cos(TURN))


def ground_scale(points, width=1.0):
    """Screen x for a world point; a figure's width scale is per-figure."""
    return project(points)[0]


def lerp(a, b, t):
    return (1-t)*np.array(a, dtype=float) + t*np.array(b, dtype=float)


def unit(vector):
    n = np.linalg.norm(vector)
    return vector / n if n else vector


# Each ramp pairs the cool ambient fill with the warm beam light.
SKIN = (('#6d4c52', '#8d6159', '#a8786a'), ('#bd8679', '#d8a189', '#f4c09b'))
SMOCK = (('#10303a', '#1d4a50', '#2b615f'), ('#3d7c78', '#4f9089', '#7cbcab'))
BREECHES = (('#2a2733', '#3b3543', '#4c424f'), ('#4a424f', '#5f5263', '#7b6978'))
WOOD = (('#3a2a2a', '#544036', '#6b5341'), ('#8a6a4a', '#a9835a', '#c69f6e'))
CRATE = (('#4a3a2e', '#66503a', '#7f6544'), ('#a67f4f', '#c09a63', '#dcb57d'))
LEDGER = (('#3b3a44', '#55525c', '#6d6a73'), ('#9a948a', '#b8b0a2', '#d8d0c0'))
# Pages, not covers: an open ledger reads by being much lighter than everything around
# it, in shade as well as in the beam. A reader called the grey-ledger version "two slate
# boards", so the leaves get their own ramp instead of borrowing the cover's.
PAPER = (('#a9a89f', '#c6c2b6', '#ded7c6'), ('#f0e8d6', '#faf2e0', '#fffcef'))
# Ruled lines and lettering: dark enough to survive on lit paper, and only ever as thin
# geometry lying on the leaf, never as an authored outline.
INK = (('#191b20', '#23262c', '#2e3238'), ('#3b4047', '#4b5159', '#5e656e'))
IRON = (('#22262e', '#333a44', '#444d58'), ('#6a7480', '#86909b', '#a6b0ba'))


def color(ramp, normal, lit):
    strength = float(normal @ LIGHT)
    return ramp[lit][int(strength > -.06) + int(strength > .45)]


def strip_value(p):
    x, y, depth = project(p)
    return y - BEAM_FALL*(x-ORIGIN) - BEAM_DEPTH*depth


def bisect_face(points, field):
    """Partition a polygon at a signed linear field, keeping true 3D positions."""
    negative, positive = [], []
    for a, b in zip(points, points[1:] + points[:1]):
        fa, fb = field(a), field(b)
        if fa*fb < 0:
            seam = lerp(a, b, fa/(fa-fb))
            negative.append(seam)
            positive.append(seam)
        if fb <= 0:
            negative.append(b)
        if fb >= 0:
            positive.append(b)
    return negative, positive



class Mesh:
    """Collects world-space faces; occlusion is decided later, never here."""

    def __init__(self):
        self.faces = []

    def tri(self, name, ramp, points, outward):
        p = [np.array(q, dtype=float) for q in points]
        n = np.cross(p[1]-p[0], p[2]-p[0])
        if np.linalg.norm(n) < 1e-9:
            return
        n = unit(n) * (1 if n @ outward >= 0 else -1)
        turned = n[2]*math.cos(TURN) - n[0]*math.sin(TURN) - n[1]*TILT
        if turned <= 1e-8:
            return
        below, rest = bisect_face(p, lambda q: strip_value(q)-BEAM_LOW)
        warm, above = bisect_face(rest, lambda q: strip_value(q)-BEAM_HIGH)
        for zone, lit in ((below, False), (warm, True), (above, False)):
            for k in range(1, len(zone)-1):
                self.faces.append((tuple(map(project, zone[:1] + zone[k:k+2])),
                                   color(ramp, n, lit), name))

    def quad(self, name, ramp, points, outward):
        a, b, c, d = points
        self.tri(name, ramp, (a, b, c), outward)
        self.tri(name, ramp, (a, c, d), outward)

    def wrap(self, name, ramp, rings, centers, ends=True):
        for i, (a, b) in enumerate(zip(rings, rings[1:])):
            mid = (np.array(centers[i]) + centers[i+1])/2
            for j in range(len(a)):
                k = (j+1) % len(a)
                self.quad(name, ramp, (a[j], a[k], b[k], b[j]),
                          np.mean((a[j], a[k], b[k], b[j]), axis=0)-mid)
        if ends:
            for i, j in ((0, 1), (-1, -2)):
                for k in range(len(rings[i])):
                    n = len(rings[i])
                    self.tri(name, ramp,
                             (centers[i], rings[i][k], rings[i][(k+1) % n]),
                             np.array(centers[i])-centers[j])

    def box(self, name, ramp, low, high):
        """Axis-aligned slab in world coordinates; only outward faces survive."""
        for dim in range(3):
            a, b = (dim+1) % 3, (dim+2) % 3
            for bound, sign in ((low, -1), (high, 1)):
                corners = []
                for qa, qb in ((low, low), (low, high), (high, high), (high, low)):
                    p = list(bound)
                    p[a], p[b] = qa[a], qb[b]
                    corners.append(p)
                self.quad(name, ramp, corners, np.eye(3)[dim]*sign)

    def wedge(self, name, ramp, low, high, h0, h1):
        """Prism flat at `low[1]`, whose top face slopes from `h0` at u=low[0] to `h1` at
        u=high[0]. Sloping in u matters: screen y is FLOOR - h + TILT*v, so a rise in the
        *depth* direction is largely cancelled by the tilt (TILT .30 is two-thirds of
        sin TURN), while a rise across u maps straight onto screen y.
        """
        u0, v0, u1, v1 = low[0], low[2], high[0], high[2]
        base = low[1]
        def top(u, v):
            # h0/h1 are absolute world heights, like every other `h` in this builder; the
            # base is the slab's underside. Adding base to them here produced a book 127
            # high with a 240-high face, which rendered as a wall.
            t = (u - u0)/(u1 - u0) if u1 != u0 else 0.
            return (1-t)*h0 + t*h1
        self.quad(name, ramp, ((u0, top(u0, v0), v0), (u1, top(u1, v0), v0),
                               (u1, top(u1, v1), v1), (u0, top(u0, v1), v1)), HX)
        self.quad(name, ramp, ((u0, base, v0), (u1, base, v0),
                               (u1, base, v1), (u0, base, v1)), -HX)
        self.quad(name, ramp, ((u0, base, v0), (u1, base, v0),
                               (u1, top(u1, v0), v0), (u0, top(u0, v0), v0)), -VX)
        self.quad(name, ramp, ((u0, base, v1), (u1, base, v1),
                               (u1, top(u1, v1), v1), (u0, top(u0, v1), v1)), VX)
        self.quad(name, ramp, ((u0, base, v0), (u0, base, v1),
                               (u0, top(u0, v1), v1), (u0, top(u0, v0), v0)), -UX)
        self.quad(name, ramp, ((u1, base, v0), (u1, base, v1),
                               (u1, top(u1, v1), v1), (u1, top(u1, v0), v0)), UX)


def ring(p, a, b, ar, br):
    # a and b are unit 3-D axes across the section; depth is carried by them.
    return [np.array(p, dtype=float) + a*ar*math.cos(2*math.pi*i/SAMPLES)
            + b*br*math.sin(2*math.pi*i/SAMPLES) for i in range(SAMPLES)]


def loft(mesh, name, ramp, levels, ends=True):
    """Horizontal sections: (centre, radius along a, radius along b)."""
    centers = [np.array(p, dtype=float) for p, _, _ in levels]
    rings = [ring(p, UX, VX, ra, rb) for p, ra, rb in levels]
    mesh.wrap(name, ramp, rings, centers, ends=ends)


def tube(mesh, name, ramp, sections, twist=None):
    """Taper along a joint chain; a bend shares one section, never two caps."""
    centers = [np.array(p, dtype=float) for p, _, _ in sections]
    rings = []
    for i, (p, ar, br) in enumerate(sections):
        t = unit(centers[min(i+1, len(centers)-1)] - centers[max(i-1, 0)])
        a = UX - t*(t @ UX)
        if np.linalg.norm(a) < 1e-6:
            a = VX - t*(t @ VX)
        a = unit(a)
        if twist is not None:
            ang = twist[i]
            a = a*math.cos(ang) + np.cross(t, a)*math.sin(ang)
        rings.append(ring(p, a, unit(np.cross(t, a)), ar, br))
    mesh.wrap(name, ramp, rings, centers)
    return rings


def disc(mesh, name, ramp, centre, axis, radius, thickness, spin=0.):
    """A wheel: a short cylinder whose axis lies horizontal, so it stands upright.

    `centre` is the hub; `axis` the direction across the wheel (u or v). The rim
    is two rings offset along that axis, joined by the wrap's own side faces.
    """
    c = np.array(centre, dtype=float)
    ax = unit(np.array(axis, dtype=float))
    # The wheel's own up/horizontal axes, both square to the hub axis.
    up = unit(HX - ax*(ax @ HX))
    side = unit(np.cross(ax, up))
    half = thickness/2
    rings = [ring(c - ax*half, side*math.cos(spin) + up*math.sin(spin),
                  -side*math.sin(spin) + up*math.cos(spin), radius, radius),
             ring(c + ax*half, side*math.cos(spin) + up*math.sin(spin),
                  -side*math.sin(spin) + up*math.cos(spin), radius, radius)]
    mesh.wrap(name, ramp, rings, [c - ax*half, c + ax*half])


def two_bone_elbow(root, end, pole, upper, fore):
    """Cosine-rule elbow on the root-end chord, bulging toward `pole`."""
    chord = end - root
    span = float(np.linalg.norm(chord))
    if span > upper + fore or span < abs(upper - fore):
        raise ValueError(f'cannot reach: span {span:.2f} vs bones {upper:.2f}+{fore:.2f}')
    axis = chord/span
    base = root + axis*((upper*upper - fore*fore + span*span)/(2*span))
    height = math.sqrt(max(0., upper*upper - float(np.linalg.norm(base-root))**2))
    out = np.array(pole, dtype=float) - base
    out = out - axis*(out @ axis)
    if np.linalg.norm(out) < 1e-9:
        out = np.cross(axis, HX)
    return base + unit(out)*height


def svg_page(background, body, group_transform=None, clips=''):
    """One visible drawing per plate: background, then depth-resolved solids."""
    ids, solids = {}, []
    for d, fill, part in visible_regions(body.faces):
        ids[part] = ids.get(part, 0)+1
        solids.append(f'<path id="{part}-{ids[part]}" d="{d}" fill="{fill}"/>')
    tf = f' transform="{group_transform}"' if group_transform else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {FRAME_W} {FRAME_H}">' + background + clips
            + f'<g id="figure"{tf}><g id="depth-visible-solids">'
            + ''.join(solids) + '</g></g></svg>')


def raster(svg_text, png, width=W, height=H):
    r, c, g = (C.CDLL(find_library(n)) for n in ('rsvg-2', 'cairo', 'gobject-2.0'))
    P, I, S = C.c_void_p, C.c_int, C.c_char_p

    def bind(lib, name, ret, *args):
        f = getattr(lib, name)
        f.restype, f.argtypes = ret, args
        return f
    raw = svg_text.encode('utf8')
    handle = bind(r, 'rsvg_handle_new_from_data', P, S, C.c_size_t, P)(raw, len(raw), None)
    assert handle, 'librsvg refused the document'
    surf = bind(c, 'cairo_image_surface_create', P, I, I, I)(0, width, height)
    ctx = bind(c, 'cairo_create', P, P)(surf)
    try:
        assert bind(r, 'rsvg_handle_render_cairo', I, P, P)(handle, ctx)
        assert not bind(c, 'cairo_surface_write_to_png', I, P, S)(surf, str(png).encode())
    finally:
        bind(c, 'cairo_destroy', None, P)(ctx)
        bind(c, 'cairo_surface_destroy', None, P)(surf)
        bind(g, 'g_object_unref', None, P)(handle)


def write_plate(outdir, name, picture):
    outdir.mkdir(exist_ok=True, parents=True)
    svg_path = outdir/f'{name}.svg'
    svg_path.write_text(picture, encoding='utf8')
    png = outdir/f'{name}.png'
    raster(picture, png)
    digest = hashlib.sha256(png.read_bytes()).hexdigest()
    print(f'{name}: {png.stat().st_size} B {digest}', flush=True)
    return digest
