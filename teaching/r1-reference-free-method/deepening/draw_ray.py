#!/usr/bin/env python3
"""渐深 — two poses of the same ray, with a fixed camera."""
from __future__ import annotations

import argparse
import bisect
from dataclasses import dataclass
import math as m
from pathlib import Path
import random
import subprocess
import sys

from raster import png

BASE_SHA = '29c4fc7525920ca6d9f458d784313655d822628c'
PANEL = (684, 790)
WIDTH, HEIGHT = 1400, 822
ROOT = .66
SPAN = 2.42
VIEW_PITCH = .68
VIEW_YAW = .20
CHORD_INTERVALS = 8
WING_INTERVALS = 20


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def mul(a, k):
    return tuple(k*x for x in a)


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def unit(a):
    return mul(a, 1/m.sqrt(dot(a,a)))


def mix(a, b, t):
    return add(mul(a,1-t),mul(b,t))


def clamp(k):
    return min(1, max(0,k))


def rgb(a,b,t):
    return '#' + ''.join(f'{round(k):02x}' for k in mix(a,b,clamp(t)))


def f(x):
    return f'{x:.4f}'.rstrip('0').rstrip('.') or '0'


@dataclass(frozen=True)
class Stroke:
    segments: tuple
    color: str
    width: float
    opacity: float = 1


class Ray:
    """The disk is indexed in material coordinates (signed span, chord fraction).

    The one control is a torque-like actuator at the shoulders. The angle at
    each rib is the root angle plus the integral of a distributed curvature;
    span is integrated in fixed-length steps, not keyed world coordinates.
    This is a kinematic rule for a drawing, not a swimming simulation.
    """
    def __init__(self, drive):
        self.drive = drive
        body = (-1, -.82, -.68, -.54, -.39, -.24, 0, .24, .39, .54, .68, .82, 1)
        self.rows = tuple(-1-i/WING_INTERVALS for i in range(WING_INTERVALS,0,-1)) + body + tuple(1+i/WING_INTERVALS for i in range(1,WING_INTERVALS+1))
        self.grid = [tuple(self.point(s,j/CHORD_INTERVALS) for j in range(CHORD_INTERVALS+1)) for s in self.rows]
        self.faces = {}
        self.components = []
        self.strokes = []

    def root_delta(self, side):
        return self.drive*(.15 if side > 0 else -.13)

    def angle(self, side, u):
        # Local boundary angle is the actuator input to the rest of the wing;
        # the outer, more compliant material turns further under that input.
        root_delta = self.root_delta(side)
        compliance = 1.84/.15 if side > 0 else .54/.13
        return .13 + root_delta + (.035 + compliance*root_delta)*u**1.65

    def span(self, s):
        if abs(s) <= 1:
            return (ROOT*s, 0)
        side = 1 if s > 0 else -1
        u = abs(s)-1
        # At sampled material stations, each midpoint integration step is
        # exactly SPAN / WING_INTERVALS in XZ (including the first step).
        x, z = ROOT, 0.
        n = round(u*WING_INTERVALS)
        step = SPAN/WING_INTERVALS
        for i in range(n):
            theta = self.angle(side,(i+.5)/WING_INTERVALS)
            x += step*m.cos(theta)
            z += step*m.sin(theta)
        return side*x,z

    def point(self,s,t):
        a = abs(s)
        x,z = self.span(s)
        if a <= 1:
            lead = 1.0 + .30*m.exp(-((a-.58)/.21)**2) - .18*a**3
            rear = -1.03 - .21*m.cos(a*m.pi/2)**3
            dome = .27*m.cos(a*m.pi/2)**2
        else:
            u = a-1
            # Swept leading edge and slender, concave trailing edge share
            # the same tip; both states reuse this exact planform.
            center = -.105-.58*u**1.23
            half = .925*(1-u)**.95*(1-.48*m.sin(m.pi*u)) + .014*u
            lead, rear = center+half, center-half
            dome = .073*m.sin(m.pi*u)
            z += 1.37*self.root_delta(1 if s > 1 else -1)*u*t*m.sin(m.pi*u)
        y = lead+(rear-lead)*t
        p = (x, y, z + dome*m.sin(m.pi*t)**.85)
        cp, sp = m.cos(VIEW_PITCH), m.sin(VIEW_PITCH)
        cy, sy = m.cos(VIEW_YAW), m.sin(VIEW_YAW)
        x1, y1, z1 = p[0], p[1]*cp - p[2]*sp, p[1]*sp + p[2]*cp
        return (x1*cy + z1*sy, y1, -x1*sy + z1*cy)

    def tri(self,name,intent,points,fill):
        a,b,c = points
        support = SupportFrame(name, intent, a, sub(b,a), sub(c,a))
        comp = Component(name,intent,support,(Point(0,0),Point(1,0),Point(0,1)),fill)
        self.components.append(comp)
        return name

    def skin(self, camera):
        for i in range(len(self.rows)-1):
            s = (self.rows[i]+self.rows[i+1])/2
            for j in range(CHORD_INTERVALS):
                a,b,c,d = self.grid[i][j], self.grid[i+1][j], self.grid[i+1][j+1], self.grid[i][j+1]
                for k, pts in enumerate(((a,b,c),(a,c,d))):
                    normal = unit(cross(sub(pts[2],pts[0]),sub(pts[1],pts[0])))
                    face = dot(normal,camera.depth)
                    light = dot(normal,unit((-.55,.34,.76)))
                    t = (j+(.40 if k==0 else .60))/CHORD_INTERVALS
                    side = abs(s)/2
                    dorsal = .37 + .43*light + .20*m.cos(m.pi*t/1.1) - .14*m.exp(-((side-.33)/.10)**2)
                    if face < 0:
                        fill = rgb((30,92,111),(169,218,212),.33-.42*face+.15*m.sin(m.pi*t))
                    else:
                        pulse = .035*m.cos((5.7*s+2.2*t)*m.pi)
                        fill = rgb((11,48,74),(121,188,193),dorsal+pulse)
                    name = f'disk.{i}.{j}.{k}'
                    self.faces[i,j,k] = self.tri(name,'elastic disk facet',pts,fill)

    def map_uv(self, s, t):
        i = min(len(self.rows)-2,bisect.bisect_right(self.rows,s)-1)
        a = (s-self.rows[i])/(self.rows[i+1]-self.rows[i])
        j = min(CHORD_INTERVALS-1,int(t*CHORD_INTERVALS))
        b = t*CHORD_INTERVALS-j
        p = self.grid[i][j]
        q,r = self.grid[i+1][j],self.grid[i+1][j+1]
        h = self.grid[i][j+1]
        if a >= b:
            pos, k = add(add(mul(p,1-a),mul(q,a-b)),mul(r,b)), 0
        else:
            pos, k = add(add(mul(p,1-b),mul(h,b-a)),mul(r,a)), 1
        return pos, self.faces[i,j,k]

    def uv_segments(self, start, end):
        """Split a UV line at grid and triangle edges, then lift each true facet chord."""
        cuts = [0., 1.]
        for axis, edges in enumerate((self.rows, tuple(j/CHORD_INTERVALS for j in range(CHORD_INTERVALS+1)))):
            diff = end[axis] - start[axis]
            if abs(diff) > 1e-12:
                cuts.extend(t for e in edges if 1e-10 < (t := (e-start[axis])/diff) < 1-1e-10)
        cuts.sort()
        for lo, hi in zip(cuts,cuts[1:]):
            if hi-lo < 1e-10:
                continue
            a, b = mix(start,end,lo), mix(start,end,hi)
            s, t = mix(a,b,.5)
            i = min(len(self.rows)-2, bisect.bisect_right(self.rows,s)-1)
            j = min(CHORD_INTERVALS-1, int(t*CHORD_INTERVALS))
            def diagonal(p):
                return (p[0]-self.rows[i])/(self.rows[i+1]-self.rows[i]) - (p[1]*CHORD_INTERVALS-j)
            fa, fb = diagonal(a), diagonal(b)
            pts = (a, mix(a,b,fa/(fa-fb)), b) if fa*fb < -1e-20 else (a,b)
            for left, right in zip(pts,pts[1:]):
                pos_a, _ = self.map_uv(*left)
                pos_b, _ = self.map_uv(*right)
                _, owner = self.map_uv(*mix(left,right,.5))
                yield pos_a, pos_b, owner

    def uv_mark(self, fn, n, color, width, opacity):
        uv = tuple(fn(k/n) for k in range(n+1))
        segments = tuple(seg for a,b in zip(uv,uv[1:]) for seg in self.uv_segments(a,b))
        self.strokes.append(Stroke(segments,color,width,opacity))

    def marks(self):
        for side in [-1,1]:
            self.uv_mark(lambda t:(side*1.998*t,.006),72,'#b4e8e1',.014,.65)
            self.uv_mark(lambda t:(side*(.97+.96*t),.97),38,'#0c2943',.018,.7)
            # Paired eyes and a very small catch light, affixed to the head.
            self.uv_mark(lambda t:(side*(.67+.13*t),.108+.019*t),8,'#071f31',.064,1)
            self.uv_mark(lambda t:(side*(.704+.034*t),.105+.013*t),4,'#b5e1d3',.014,1)
            rng = random.Random(72+side)
            for k in range(30):
                s=rng.uniform(.02,1.87)*side
                t=rng.uniform(.11,.81)
                ll=rng.uniform(.017,.105)*(1-.24*abs(s))
                self.uv_mark(lambda q:(s+ll*q,t+.022*m.sin(q*m.pi)-.036*q),6,
                             '#b0e5cd',rng.uniform(.005,.011),rng.uniform(.10,.36))
        for i in range(3):
            self.uv_mark(lambda q:(-.22+.44*q,.27+i*.115+.055*m.sin(m.pi*q)),22,'#c2ead5',.010,.40-i*.075)

    def tail(self):
        # The tail shares the posterior disk vertex exactly. Its short root
        # fairing starts behind the disk; tail flex follows the right root angle.
        origin = self.grid[len(self.rows)//2][-1]
        n = 34
        root_turn = self.root_delta(1)
        rows = []
        for i in range(n+1):
            t = i/n
            if i==0:
                rows.append(((origin[0]-.105,origin[1]+.105,origin[2]-.023),
                             (origin[0]+.105,origin[1]+.105,origin[2]-.023)))
                continue
            x = -.13*m.sin(1.6*m.pi*t)*(t**.63) + (.43+(.56/.15)*root_turn)*t**2.6
            y = -2.90*t
            z = -.46*t + (.18+(.37/.15)*root_turn)*m.sin(1.82*m.pi*t)*t
            width = .104*(1-t)**2.8+.0025
            rows.append((add(origin,(x-width,y,z)),add(origin,(x+width,y,z))))
        self.tail_contact = origin
        for i,((a,b),(d,c)) in enumerate(zip(rows,rows[1:])):
            if i == 0:
                self.tri('tail.first.a','tail root seam',(a,b,origin),'#386f80')
                self.tri('tail.first.b','tail root seam',(a,origin,d),'#316779')
                self.tri('tail.first.c','tail root seam',(b,c,origin),'#316779')
                self.tri('tail.first.d','tail root seam',(origin,c,d),'#316779')
                continue
            fill = rgb((74,148,161),(23,71,101),(i/n)**.8)
            self.tri(f'tail.{i}.0','tapered tail',(a,b,c),fill)
            nm = self.tri(f'tail.{i}.1','tapered tail',(a,c,d),fill)
            self.strokes.append(Stroke(((a,d,nm),),'#80bec1',.011*(1-i/n)+.002,.55))


def pathline(a,b):
    return f'M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}'


def water(i):
    rng = random.Random(7421)
    w,h=PANEL
    defs = f'''<linearGradient id="water{i}" x1="0" y1="0" x2=".34" y2="1" gradientUnits="objectBoundingBox"><stop stop-color="#286178"/><stop offset=".50" stop-color="#16475e"/><stop offset="1" stop-color="#08192e"/></linearGradient>
<radialGradient id="halo{i}" cx=".45" cy="-.08" r=".87"><stop stop-color="#84d9ca" stop-opacity=".31"/><stop offset="1" stop-color="#64c6c6" stop-opacity="0"/></radialGradient>
<linearGradient id="ray{i}" x2="0" y2="1"><stop stop-color="#bcead0" stop-opacity=".20"/><stop offset="1" stop-color="#a5ebd9" stop-opacity="0"/></linearGradient>
<clipPath id="card{i}"><rect width="{w}" height="{h}"/></clipPath>'''
    shapes = [f'<rect width="{w}" height="{h}" fill="url(#water{i})"/><rect width="{w}" height="{h}" fill="url(#halo{i})"/>']
    for k in range(24):
        x=rng.uniform(-310,w)
        skew=rng.uniform(150,425)
        end=rng.uniform(330,690)
        beam=rng.uniform(9,75)
        shapes.append(f'<path d="M{x:.1f} 0h{beam:.1f}L{x+beam+skew:.1f} {end:.1f}h{-beam*3.4:.1f}Z" fill="url(#ray{i})" opacity="{rng.uniform(.10,.33):.2f}"/>')
    # Surface-wave ellipses dissolve into near-horizontal crescents.
    for j in range(38):
        x=rng.uniform(-170,w); y=rng.expovariate(.020)
        length=rng.uniform(22,156)
        shapes.append(f'<path d="M{x:.1f} {y:.1f}q{length*.52:.1f} {(-7 if j%2 else 4):.1f} {length:.1f} {-2+j%6:.1f}" fill="none" stroke="#b7e3d3" stroke-width="{rng.uniform(.45,1.15):.2f}" opacity="{rng.uniform(.04,.16):.2f}"/>')
    for k in range(550):
        x,y = rng.uniform(0,w),rng.uniform(0,h)
        r=rng.uniform(.36,1.14) if k<539 else rng.uniform(1.2,1.9)
        alpha = rng.uniform(.07,.31)*max(.45,1-y/h*.52)
        shapes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="#b2e5d9" opacity="{alpha:.2f}"/>')
    return defs, ''.join(shapes)


def camera_for_both():
    # Keep the same projection and framing for both instants.
    lean = .035
    h0 = (1,0,0)
    v0 = (0,1,0)
    h = add(mul(h0,m.cos(lean)),mul(v0,m.sin(lean)))
    v = sub(mul(v0,m.cos(lean)),mul(h0,m.sin(lean)))
    return Camera(h,v,cross(h,v))


def ray_svg(drive, camera, reverse=False):
    ray = Ray(drive)
    ray.skin(camera)
    ray.tail()
    ray.marks()
    components = tuple(reversed(ray.components)) if reverse else tuple(ray.components)
    regions = visible_scene_regions(components,camera)
    faces = component_faces(components,camera)
    # Use the same computed fill regions once as a clip for the hairline
    # seam guard, so AA compensation cannot grow the outer silhouette.
    out = ['<defs><clipPath id="silhouette'+str(drive)+'">']
    out += [f'<path d="{p}"/>' for p,col,name in regions]
    out.append(f'</clipPath></defs><g clip-path="url(#silhouette{drive})">')
    for p,col,name in regions:
        out.append(f'<path d="{p}" fill="{col}" stroke="{col}" stroke-width=".012" stroke-linejoin="round"/>')
    out.append('</g>')
    hidden, total = 0., 0.
    for stroke in ray.strokes:
        path = []
        for a,b,own in stroke.segments:
            q,r = camera.project(a),camera.project(b)
            length=m.hypot(q[0]-r[0],q[1]-r[1])
            if length < 1e-8:
                continue
            total += length
            spans = visible_segment_spans(q,r,faces,own)
            hidden += length*(1-sum(hi-lo for lo,hi in spans))
            for lo,hi in spans:
                path.append(pathline(mix(q,r,lo),mix(q,r,hi)))
        out.append(f'<path d="{"".join(path)}" fill="none" stroke="{stroke.color}" stroke-width="{f(stroke.width)}" stroke-linecap="round" opacity="{f(stroke.opacity)}"/>')
    print(f'drive={drive:.2f}: {len(faces)} support faces; {len(regions)} visible regions; {hidden:.3f}/{total:.3f} projected ink units depth-clipped')
    return ''.join(out)


def document(reverse):
    camera = camera_for_both()
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">',
           f'<rect width="{WIDTH}" height="{HEIGHT}" fill="#0c2230"/>']
    for i,drive in enumerate((.06,.93)):
        defs, background = water(i)
        parts.append(f'<defs>{defs}</defs><g transform="translate({8+700*i} 16)" clip-path="url(#card{i})">{background}')
        parts.append('<g transform="translate(334 350) scale(84 -84)">')
        parts.append(ray_svg(drive,camera,reverse))
        parts.append('</g><rect x=".5" y=".5" width="683" height="789" fill="none" stroke="#8ec8be" stroke-opacity=".22"/></g>')
    return ''.join(parts)+'</svg>\n'


def bind_release(base):
    head = subprocess.check_output(['git','-C',str(base),'rev-parse','HEAD'],text=True).strip()
    if head != BASE_SHA:
        raise ValueError(f'expected release {BASE_SHA}, found {head}')
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(base))
    global Camera, SupportFrame, Component, Point, visible_scene_regions, component_faces, visible_segment_spans
    from scripts.articulated_construction import Camera, SupportFrame, Component, Point, visible_scene_regions, component_faces
    from scripts.articulated_line_visibility import visible_segment_spans


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, required=True, help='clean checkout of the pinned release')
    parser.add_argument('--out', type=Path, required=True, help='a nonexistent dedicated output directory')
    parser.add_argument('--reverse', action='store_true', help='shuffle proof: submit surfaces in reverse order')
    args = parser.parse_args()
    base = args.base.resolve(strict=True)
    out = args.out.resolve()
    if out==base or base in out.parents:
        parser.error('output cannot be in the release checkout')
    try:
        bind_release(base)
    except ValueError as exc:
        parser.error(str(exc))
    out.mkdir()
    svg = document(args.reverse).encode()
    (out/'ray.svg').write_bytes(svg)
    png(svg,out/'ray.png',WIDTH,HEIGHT)
    print(out)


if __name__=='__main__':
    main()
