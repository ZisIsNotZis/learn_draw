"""One local drawing. Box geometry in world units; camera gives (x, y, depth)."""
import argparse
from html import escape
from math import cos, sin, radians
from pathlib import Path
from sys import path

scripts = next(p / 'scripts' for p in Path(__file__).resolve().parents
               if (p / 'scripts' / 'vector_visibility.py').is_file())
path.insert(0, str(scripts))
from vector_visibility import visible_regions

parser = argparse.ArgumentParser()
parser.add_argument('out', type=Path)
parser.add_argument('--open', type=float, default=108, dest='opening')
args = parser.parse_args()

WIDTH, DEPTH, RIM = 292, 144, 61
faces = []


def project(p):
    x, y, z = p
    return 276 + x - .52*y, 295 + .12*x + .48*y - .86*z, .4472*x + .86*y + .5424*z


def tri(name, color, a, b, c):
    faces.append((tuple(map(project, (a, b, c))), color, name))


def quad(name, color, a, b, c, d):
    tri(name, color, a, b, c)
    tri(name, color, a, c, d)


def plane(name, color, mapping, left, top, right, bottom):
    quad(name, color, *[mapping(u, v) for u, v in [(left, top), (right, top), (right, bottom), (left, bottom)]])


# Lower box: open shell around an independently visible floor.
u = 8
for y, color, name in [(0, '#226069', 'back-outer'), (DEPTH, '#317983', 'front-outer'),
                       (u, '#20515a', 'back-interior'), (DEPTH-u, '#174852', 'front-interior')]:
    outer = 'outer' in name
    plane(name, color, lambda x,z: (x,y,z), 0 if outer else u, 0 if outer else 13, WIDTH if outer else WIDTH-u, RIM)
for x, color, name in [(0, '#235c66', 'left-outer'), (WIDTH, '#205964', 'right-outer'),
                       (u, '#337480', 'left-interior'), (WIDTH-u, '#28616b', 'right-interior')]:
    outer = 'outer' in name
    plane(name, color, lambda y,z: (x,y,z), 0 if outer else u, 0 if outer else 13, DEPTH if outer else DEPTH-u, RIM)
plane('floor', '#417b80', lambda x,y:(x,y,13), u, u, WIDTH-u, DEPTH-u)
for l,t,r,b in [(0,0,WIDTH,u),(0,DEPTH-u,WIDTH,DEPTH),(0,u,u,DEPTH-u),(WIDTH-u,u,WIDTH,DEPTH-u)]:
    plane('box-rim', '#7eb2aa', lambda x,y:(x,y,RIM), l,t,r,b)
plane('front-rolled-edge', '#205660', lambda x,z:(x,DEPTH+.02,z), 0,0,WIDTH,9)
for x in (59, WIDTH-59):
    plane('latches', '#204b54', lambda u,z:(u,DEPTH+.4,z), x-13,29,x+13,RIM-7)
    plane('latches', '#d3b477', lambda u,z:(u,DEPTH+.8,z), x-10,34,x+10,RIM-8)
    plane('latches', '#f2d7a0', lambda u,z:(u,DEPTH+.9,z), x-10,RIM-15,x+10,RIM-8)
plane('badge', '#86a9a2', lambda x,z:(x,DEPTH+.3,z), 128,23,164,32)

# Lid and inset panel share the hinge axis at the back rim.
a = radians(args.opening)

def lid(x, v, lift=0):
    return x, v*cos(a) + lift*sin(a), RIM + v*sin(a) - lift*cos(a)

plane('lid-skin', '#235c65', lid, 0, 0, WIDTH, DEPTH)
plane('lid-liner', '#51928f', lambda x,v: lid(x,v,.6), 8,8,WIDTH-8,DEPTH-8)
plane('lid-inset', '#387a7d', lambda x,v: lid(x,v,1), 21,22,WIDTH-21,DEPTH-21)
for v in (36, DEPTH-36):
    plane('lid-pressings', '#44888a', lambda x,y: lid(x,y,1.5), 36,v,WIDTH-36,v+4)
for x in (36, WIDTH-36):
    plane('hinges', '#c0a271', lambda u,v: lid(u,v,1.8), x-14,0,x+14,14)
quad('lid-edge', '#8eb9ac', lid(0,DEPTH),lid(WIDTH,DEPTH),lid(WIDTH,DEPTH,-8),lid(0,DEPTH,-8))
quad('lid-end', '#124957', lid(WIDTH,0),lid(WIDTH,DEPTH),lid(WIDTH,DEPTH,-8),lid(WIDTH,0,-8))

# Wrench laid across the hollow. Hand-built flat profile in three convex pieces
# so the open jaw is real negative space, not a background-colored cutout.
# The underside rests flat at z=13, the floor height. In plan, the
# shaft runs almost parallel to the long rim, clear of the rear wall.
def wrench(u, v, lift=0):
    return 49 + u, 49 - .034*u + v, 17 + lift


def metal(name, color, points, h):
    for i in range(1, len(points)-1):
        tri(name, color, wrench(*points[0], h), wrench(*points[i], h), wrench(*points[i+1], h))


parts = [
    [(0,-5),(7,-11),(113,-11),(132,-18),(132,18),(113,11),(7,11),(0,5)],
    [(129,-18),(151,-31),(173,-28),(181,-21),(158,-14),(150,-3),(129,1)],
    [(129,1),(150,-3),(158,12),(183,16),(177,25),(154,32),(129,18)],
]
for points in parts:
    metal('wrench-thickness', '#4f6468', points, -4)
    for (u1,v1), (u2,v2) in zip(points, points[1:]+points[:1]):
        quad('wrench-thickness', '#4f6468', wrench(u1,v1),wrench(u2,v2),wrench(u2,v2,-4),wrench(u1,v1,-4))
    metal('wrench', '#e2e5d5', points, 0)
metal('wrench-grip', '#9aaea7', [(13,-4),(106,-4),(115,0),(106,4),(13,4),(9,0)], .15)
metal('wrench-shine', '#faf4de', [(137,-18),(152,-27),(167,-25),(152,-22),(139,-14)], .15)


def poly(points):
    return ' '.join(f'{x:.1f},{y:.1f}' for x,y,*_ in points)


svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="496" viewBox="0 0 720 496">',
       '<defs><linearGradient id="wall" x2="0" y2="1"><stop stop-color="#f3e5ce"/><stop offset="1" stop-color="#faecd3"/></linearGradient>',
       '<linearGradient id="wood" x2="0" y2="1"><stop stop-color="#dcb789"/><stop offset="1" stop-color="#edcca0"/></linearGradient>',
       '<filter id="soft" x="-30%" width="160%" y="-80%" height="260%"><feGaussianBlur stdDeviation="9"/></filter></defs>',
       '<rect width="720" height="496" fill="url(#wall)"/>',
       '<path d="M0 309L720 251V496H0Z" fill="url(#wood)"/>',
       '<path d="M0 357L720 300M0 450L720 385" fill="none" stroke="#af7b54" stroke-width="1.5" opacity=".20"/>',
       '<path d="M38 411l104 -8m466 -51l65 -6m-127 69l102 -9m-444 52l111 -9" fill="none" stroke="#b5835d" stroke-width="2" stroke-linecap="round" opacity=".16"/>']
shadow = [project(p) for p in [(-13,-10,0),(WIDTH+40,-13,0),(WIDTH+88,63,0),(WIDTH+30,DEPTH+29,0),(-13,DEPTH+19,0)]]
svg.append(f'<polygon points="{poly(shadow)}" fill="#835b48" opacity=".33" filter="url(#soft)"/>')
contact = [project(p) for p in [(-5,3,0),(WIDTH+22,0,0),(WIDTH+11,DEPTH+5,0),(-5,DEPTH+4,0)]]
svg.append(f'<polygon points="{poly(contact)}" fill="#705049" opacity=".21"/>')
for d, color, name in visible_regions(faces):
    svg.append(f'<path data-part="{escape(name)}" fill="{color}" d="{d}"/>')
args.out.parent.mkdir(parents=True, exist_ok=True)
args.out.write_text('\n'.join(svg + ['</svg>\n']), encoding='utf-8')
