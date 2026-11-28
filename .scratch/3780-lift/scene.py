#!/usr/bin/env python3
"""A woven runner and a rising crossbar. World axes: x across, y away, z up."""
from argparse import ArgumentParser
from math import asinh, cos, hypot, pi, sin, sqrt
from os import environ
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = Path(environ.get('LEARN_DRAW_ROOT', HERE.parents[1])).resolve()
sys.path[:0] = [str(ROOT), str(ROOT / '.scratch/3567-transfer/toolkit')]
from scripts.vector_visibility import visible_regions
from limb import raster

W, H = 960, 700
STATES = {'hung': 37., 'lifted': 246.}  # height of the same crossbar's top edge
ANCHOR_X, ANCHOR_Z, HALF_WIDTH = 178., 194., 65.
CLOTH_LENGTH = 422.
CROWN_WIDTH, CROWN_DROP, CROWN_Y = 10., 17., 82.
SAMPLES = 40  # equal material intervals per half of the cloth in either pose


def primitive(p):
    return (p * hypot(1, p) + asinh(p)) / 2


class Span:
    """A sagging quadratic of specified length between two cross sections."""
    def __init__(self, x0, z0, x1, z1, length):
        self.x0, self.z0 = x0, z0
        self.dx, self.dz = x1 - x0, z1 - z0
        if length <= hypot(self.dx, self.dz):
            raise ValueError('the endpoints require more cloth, or a taut profile')
        self.sag = 0.
        low, high = 0., length
        for _ in range(60):
            self.sag = (low + high) / 2
            if self.arc(1.) < length:
                low = self.sag
            else:
                high = self.sag

    def arc(self, t):
        slope, width = self.dz / self.dx, 4 * self.sag / self.dx
        return self.dx * (primitive(slope + width * (2*t - 1)) - primitive(slope - width)) / (2 * width)

    def point(self, length):
        low, high = 0., 1.
        if length <= 0.:
            high = 0.
        elif length >= self.arc(1.) - 1e-10:
            low = 1.
        else:
            for _ in range(48):
                t = (low + high) / 2
                if self.arc(t) < length:
                    low = t
                else:
                    high = t
        t = (low + high) / 2
        return self.x0 + self.dx*t, self.z0 + self.dz*t - 4*self.sag*t*(1-t)


def cloth_sections(crown_z):
    """Solve one free span, or two spans sharing the material midpoint at the ridge."""
    a, b = (-ANCHOR_X, ANCHOR_Z), (ANCHOR_X, ANCHOR_Z)
    free = Span(*a, *b, CLOTH_LENGTH)
    if crown_z <= free.point(CLOTH_LENGTH/2)[1]:
        return [free.point(CLOTH_LENGTH*i / (2*SAMPLES)) for i in range(2*SAMPLES+1)]
    center = (0., crown_z)
    return [s.point(CLOTH_LENGTH*i/(2*SAMPLES))
            for s, start in [(Span(*a, *center, CLOTH_LENGTH/2), 0),
                             (Span(*center, *b, CLOTH_LENGTH/2), 1)]
            for i in range(start, SAMPLES+1)]


def project(p):
    x, y, z = p
    yaw, pitch, scale = .235, .33, 1.76
    u, v = x*cos(yaw)+y*sin(yaw), -x*sin(yaw)+y*cos(yaw)
    return 482+scale*u, 545+scale*(-v*sin(pitch)-z*cos(pitch)), -v*cos(pitch)+z*sin(pitch)


def projected(faces):
    return [(tuple(map(project, tri)), color, name) for tri, color, name in faces]


def quad(faces, a, b, c, d, color, name):
    faces.extend([((a, b, c), color, name), ((a, c, d), color, name)])


def block(f, x0, x1, y0, y1, z0, z1, colors, name):
    q = [(x0,y0,z0), (x1,y0,z0), (x1,y1,z0), (x0,y1,z0),
         (x0,y0,z1), (x1,y0,z1), (x1,y1,z1), (x0,y1,z1)]
    for indices, color in zip(((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)), colors):
        quad(f, *(q[i] for i in indices), color, name)


WALNUT = ('#d5a575', '#9d644e', '#764950', '#87564d', '#b87d5c')
MAPLE = ('#f6cd91', '#d79561', '#a76046', '#bc7253', '#eab278')
PAINT = ('#789994', '#486e6c', '#34585d', '#3b6361', '#597d73')
BRASS = ('#f3c883', '#bc8e61', '#996950', '#9c7051', '#dca36c')


def screw(f, x, y, z, radius, color, name):
    for i in range(12):
        a, b = (2*pi*k/12 for k in (i, i+1))
        f.append((((x,y,z), (x+radius*cos(a),y+radius*sin(a),z),
                   (x+radius*cos(b),y+radius*sin(b),z)), color, name))
    block(f,x-radius*.6,x+radius*.6,y-.7,y+.7,z,z+.1,('#755448',)*5,name)


def stand_faces():
    f = []
    for sign in (-1,1):
        # The top of the middle ledge ends exactly at the cloth attachment plane.
        a, b = sorted((sign*ANCHOR_X, sign*203.))
        mid = (a+b)/2
        block(f,mid-31,mid+31,-91,91,0,10,WALNUT,'end foot')
        block(f,mid-25,mid+25,-84,84,10,16,MAPLE,'end foot rim')
        for loc in (-69., 69.):
            block(f,mid-10,mid+10,loc-8,loc+8,16,ANCHOR_Z-9,PAINT,'end legs')
            block(f,mid-11,mid+11,loc-9,loc+9,22,32,WALNUT,'end sockets')
        block(f,a,b,-78,78,ANCHOR_Z-13,ANCHOR_Z,MAPLE,'end ledge')
        # A narrow clamping cap overlaps only the first few units of cloth.
        c, d = sorted((sign*174.5,sign*207.5))
        block(f,c,d,-75,75,ANCHOR_Z,ANCHOR_Z+9,WALNUT,'end clamp')
        block(f,c+.7,d-.7,-74,74,ANCHOR_Z+9,ANCHOR_Z+11,MAPLE,'end clamp inlay')
        for y in (-69.,69.):
            screw(f,mid,y,ANCHOR_Z+11.03,3.2,'#88604b','end clamp screw')
    block(f,-43,43,-82,-49,0,7,WALNUT,'lift foot')
    block(f,-37,37,-78,-53,7,12,MAPLE,'lift foot rim')
    return f


def support_faces(z):
    f = []
    # Only the extension of the square jack and the rigid crossbar change height.
    block(f,-8,8,-73,-59,12,z-CROWN_DROP,PAINT,'lift column')
    block(f,-13,13,-75,-57,12,17,WALNUT,'lift socket')
    block(f,-13,13,-75,-57,17,20,BRASS,'lift socket lip')
    y0, y1 = -CROWN_Y, CROWN_Y
    za, w = z-CROWN_DROP, CROWN_WIDTH
    def p(x, y, z_):
        return x,y,z_
    for x, fill in [(-w, '#efbb7d'), (w, '#b87852')]:
        quad(f,p(x,y0,za),p(0,y0,z),p(0,y1,z),p(x,y1,za),fill,'lift crown')
    f.extend([((p(-w,y0,za),p(w,y0,za),p(0,y0,z)), '#b77657','lift crown'),
              ((p(-w,y1,za),p(w,y1,za),p(0,y1,z)), '#88534e','lift crown')])
    quad(f,p(-w,y0,za),p(-w,y1,za),p(w,y1,za),p(w,y0,za),'#75474b','lift crown')
    return f


def cloth_faces(rows):
    f = []
    for (a, z), (b, w) in zip(rows, rows[1:]):
        quad(f, (a,-HALF_WIDTH,z), (b,-HALF_WIDTH,w), (b,HALF_WIDTH,w), (a,HALF_WIDTH,z),
             '#bd5949', 'cloth')
    return f


def mix(a, b, t):
    return '#' + bytes(round(u+(v-u)*t) for u,v in zip(bytes.fromhex(a),bytes.fromhex(b))).hex()


def cloth_decoration(rows):
    """Draw in material coordinates on the same mesh, then clip to visible cloth."""
    motif_length, steps = 452., len(rows)-1
    def px(u, v):
        s = max(0., min(float(steps), u / motif_length * steps))
        i = min(steps-1, int(s))
        t = s-i
        (a,z), (b,w) = rows[i:i+2]
        return project((a+(b-a)*t, v, z+(w-z)*t))[:2]

    def mark(points, fill='none', stroke=None, size=None, closed=True):
        pts = points + [points[0]] if closed else points
        coords = []
        for (u,v), (nu,nv) in zip(pts, pts[1:]):
            coords.append(px(u,v))
            a,b = sorted((u,nu))
            cut = [i*motif_length/steps for i in range(1,steps) if a < i*motif_length/steps < b]
            if nu < u:
                cut.reverse()
            coords.extend(px(c,v+(nv-v)*(c-u)/(nu-u)) for c in cut)
        coords.append(px(*pts[-1]))
        d = ' L '.join(f'{x:.4f} {y:.4f}' for x,y in coords)
        ink = f' stroke="{stroke}" stroke-width="{size}"' if stroke else ''
        return f'<path d="M {d}{" Z" if closed else ""}" fill="{fill}"{ink}/>'

    part = ['<g data-component="woven design" clip-path="url(#cloth-window)">']
    # One light; varying facet slope affects the whole strip before any decoration.
    for i, ((x,z),(b,w)) in enumerate(zip(rows,rows[1:])):
        d = (w-z)/(b-x)
        lit = max(0., min(1., (.73+.61*d)/sqrt(1+d*d)))
        u, v = motif_length*i/steps, motif_length*(i+1)/steps
        paint = mix('853a42','eb8962',round(lit*14)/14)
        part.append(mark([(u,-65),(v,-65),(v,65),(u,65)],paint))
    # Woven colors repeat at fixed lengths along the very same cloth, even through the crest.
    for low, high, color in [(-65,-61,'#603c48'), (61,65,'#603c48'),
                             (-60,-56,'#f2c993'),(56,60,'#f2c993'),
                             (-51,-49,'#f2b480'),(49,51,'#f2b480'),
                             (-37,-28,'#eec08c'),(28,37,'#eec08c'),
                             (-34,-31,'#3d6870'),(31,34,'#3d6870')]:
        part.append(mark([(0,low),(motif_length,low),(motif_length,high),(0,high)],color))
    for u0 in range(20, 433, 6):
        for v0 in (-58,58):
            part.append(mark([(u0,v0-.6),(u0+2.4,v0+.6)],stroke='#9a5854',size='.82',closed=False))
    for u in (31, 70, 109, 148, 187, 226, 265, 304, 343, 382, 421):
        def lozenge(a,b,ink):
            part.append(mark([(u-a,0),(u,-b),(u+a,0),(u,b)],ink))
        lozenge(16,19,'#f2c48f')
        lozenge(11.5,13.5,'#a8544e')
        lozenge(7,8.5,'#426771')
        lozenge(3,3.5,'#f4cc94')
        for y0 in (-23,23):
            part.append(mark([(u-2.5,y0),(u,y0+2.5),(u+2.5,y0),(u,y0-2.5)], '#f1b689'))
    for u in (13, 17, 435, 439):
        part.append(mark([(u,-55),(u+1.8,-55),(u+1.8,55),(u,55)], '#efbe8c'))
    # Subtle dash grain rests on the cloth and never crosses an occlusion boundary.
    part.append('<g opacity=".25">')
    for i, u in enumerate(range(21, 431, 4)):
        for j, v in enumerate(range(-54, 55, 9)):
            k = ((i*47+j*89) % 13)/13
            part.append(mark([(u+k,v+2*k),(u+1.8+k,v+2*k)],stroke='#ffda9b',size='.58',closed=False))
    part.extend(('</g>', '</g>'))
    return part


SET = '''<defs>
  <linearGradient id="wall" x2=".88" y2="1"><stop stop-color="#4c7771"/><stop offset="1" stop-color="#233e48"/></linearGradient>
  <linearGradient id="ground" x2=".84" y2="1"><stop stop-color="#e5b884"/><stop offset=".58" stop-color="#b68269"/><stop offset="1" stop-color="#876167"/></linearGradient>
  <radialGradient id="shade"><stop stop-color="#463942" stop-opacity=".55"/><stop offset="1" stop-color="#493a48" stop-opacity="0"/></radialGradient>
  <pattern id="paper" width="23" height="19" patternUnits="userSpaceOnUse"><path d="M2 2h1m10 3h1m4 8h1M5 17h1" stroke="#f5dcb0" opacity=".14" stroke-linecap="round"/></pattern>
</defs>
<path d="M0 0H960V700H0Z" fill="url(#wall)"/>
<path d="M0 0H464L250 405H0Z" fill="#98aa86" opacity=".2"/>
<path d="M0 0H72L34 405H0Z" fill="#e0cf9b" opacity=".08"/>
<path d="M0 404H960V700H0Z" fill="url(#ground)"/>
<path d="M0 404H960" stroke="#e8b989" stroke-width="2" opacity=".48"/>
<path d="M0 478L249 404H481L0 628Z" fill="#ffe0a2" opacity=".20"/>
<path d="M0 0H960V700H0Z" fill="url(#paper)"/>
<ellipse cx="508" cy="551" rx="389" ry="88" transform="rotate(5 508 551)" fill="url(#shade)"/>
<ellipse cx="176" cy="510" rx="105" ry="39" transform="rotate(-12 176 510)" fill="url(#shade)"/>
<ellipse cx="811" cy="591" rx="100" ry="29" transform="rotate(8 811 591)" fill="url(#shade)"/>
<ellipse cx="489" cy="602" rx="93" ry="30" fill="url(#shade)"/>'''


def world(crown_z):
    rows = cloth_sections(crown_z)
    return rows, stand_faces() + support_faces(crown_z) + cloth_faces(rows)


def svg(rows, faces):
    regions = list(visible_regions(faces))
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">', SET]
    for i,(d,color,name) in enumerate(regions):
        parts.append(f'<path id="fill-{i}" data-component="{name}" fill="{color}" d="{d}"/>')
    cloth = ''.join(d for d, _, name in regions if name == 'cloth')
    parts.append(f'<defs><clipPath id="cloth-window"><path d="{cloth}"/></clipPath></defs>')
    parts.extend(cloth_decoration(rows))
    parts.append('</svg>\n')
    return '\n'.join(parts)


def artwork(state):
    rows, faces = world(STATES[state])
    return svg(rows, projected(faces))


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument('output', type=Path, help='new or empty output directory')
    args = p.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    if any(args.output.iterdir()):
        p.error('output directory is not empty')
    for state in STATES:
        body = artwork(state)
        (args.output / f'{state}.svg').write_text(body, encoding='utf-8')
        raster(body, args.output / f'{state}.png', W, H)


if __name__ == '__main__':
    main()
