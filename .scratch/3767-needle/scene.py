#!/usr/bin/env python3
"""One turntable, two intentions. World coordinates are x, y (away), z (up)."""
from argparse import ArgumentParser
from math import asin, atan2, cos, hypot, pi, sin, sqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / '.scratch/3567-transfer/toolkit')]
from scripts.vector_visibility import visible_regions
from limb import raster

W, H = 960, 700
PIVOT = (145., 104., 46.)
RECORD = (-60., 4.)
RECORD_Z = 20.
TRACK = (56., 132.)
TIP = (218., 0., -21.)
REST_X = 144.
REST_YAW = atan2(-144., 11.)
SADDLE = (PIVOT[0]+144*cos(REST_YAW), PIVOT[1]+144*sin(REST_YAW), 49.)
# The stylus approaches the outer tracks on the listener's side of the label.
CUE_DIRECTION = (27., -76.)
STATES = ('park', 'play')


def quad(faces, a, b, c, d, color, name):
    faces.extend([((a, b, c), color, name), ((a, c, d), color, name)])


def block(faces, x, y, z, width, length, height, colors, name):
    """Box centered on x/y; z marks its bottom. The light comes from the upper left."""
    a, b = x - width / 2, x + width / 2
    c, d = y - length / 2, y + length / 2
    lo, hi = z, z + height
    v = [(a,c,lo), (b,c,lo), (b,d,lo), (a,d,lo),
         (a,c,hi), (b,c,hi), (b,d,hi), (a,d,hi)]
    for ids, color in zip([(4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)], colors):
        quad(faces, *(v[i] for i in ids), color, name)


def ring(faces, center, z, inner, outer, color, name, sectors=72):
    def p(r, i):
        t = 2 * pi * (i % sectors) / sectors
        return center[0] + r*cos(t), center[1] + r*sin(t), z
    for i in range(sectors):
        fill = color(i, sectors) if callable(color) else color
        if inner:
            quad(faces, p(inner,i), p(outer,i), p(outer,i+1), p(inner,i+1), fill, name)
        else:
            faces.append(((p(0,i), p(outer,i), p(outer,i+1)), fill, name))


def edge(faces, center, r, low, high, colors, name, sectors=72):
    for i in range(sectors):
        a, b = [2*pi*(k % sectors)/sectors for k in (i,i+1)]
        u = (center[0] + r*cos(a), center[1] + r*sin(a))
        v = (center[0] + r*cos(b), center[1] + r*sin(b))
        color = colors[0 if sin((a+b)/2) < -.15 else 1] if i < sectors-1 else colors[1]
        quad(faces, (*u,low), (*v,low), (*v,high), (*u,high), color, name)


def lacquer(base, shine):
    """One raking reflection in the lacquer; opposite fans on the same disc."""
    dark, light = (tuple(bytes.fromhex(c)) for c in (base, shine))
    def finish(i, sectors):
        strength = max(0., (abs(cos((i+.5)/sectors*2*pi-2.48))-.88)/.12)
        # Quantize the light once by sector, not by groove or pose.
        strength = round(strength*5)/5
        return '#%02x%02x%02x' % tuple(round(d+(l-d)*strength) for d,l in zip(dark,light))
    return finish


def pedestal(faces):
    """A crowned rest. The beam touches its ridge rather than penetrating a flat pad."""
    c, s = cos(REST_YAW), sin(REST_YAW)
    def p(a, b, z):
        return SADDLE[0]+a*c-b*s, SADDLE[1]+a*s+b*c, z
    for i, (a,b) in enumerate(((-10,0), (0,10))):
        za, zb = (46.,49.) if i == 0 else (49.,46.)
        quad(faces,p(a,-9,za),p(b,-9,zb),p(b,9,zb),p(a,9,za),
             ('#a4947f','#776f64')[i], 'rest ridge')
        for w, color in ((-9,'#2e4d51'),(9,'#466367')):
            quad(faces,p(a,w,5),p(b,w,5),p(b,w,zb),p(a,w,za),color,'rest pedestal')
    for a, color in ((-10,'#25444a'),(10,'#203840')):
        quad(faces,p(a,-9,5),p(a,9,5),p(a,9,46),p(a,-9,46),color,'rest pedestal')


def machine():
    f = []
    # Housed in walnut with a petrol-blue inset and ivory controls.
    block(f, 0, 0, -31, 465, 340, 33, ('#97604c','#703d3d','#562f35','#613734','#8a5142'), 'walnut case')
    block(f, 0, 0, 2, 450, 325, 3, ('#34535a','#1c3b42','#25464a','#26454b','#355658'), 'blue deck')
    for x in (-174, -160, -146):
        block(f, x, -148, 5, 4, 3, .5, ('#e8d1a5',)*5, 'speed marks')
    for x, color in ((-202,'#fed08b'), (-185,'#a77e61')):
        ring(f, (x,-148), 6., 0., 3., color, 'indicator', 16)
    for x, y, radii in ((191,-123,(22,17)), (191,-75,(12,9))):
        outer, inner = radii
        edge(f, (x,y), outer, 5, 11, ('#132d36','#27454b'), 'knob seat', 24)
        ring(f, (x,y), 11, inner, outer, '#132d36', 'knob seat', 24)
        edge(f, (x,y), inner, 11, 18, ('#b38d63','#d7ac74'), 'knob', 24)
        ring(f, (x,y), 18, 0, inner, '#e5bf89', 'knob', 24)
        block(f, x-4, y-3, 18, 1.8, inner*.9, .3, ('#69454b',)*5, 'knob slot')
    edge(f, RECORD, 146, 6, 10, ('#101d2a','#162d34'), 'platter side')
    edge(f, RECORD, 146, 11, 17, ('#101d2a','#162d34'), 'platter side')
    edge(f, RECORD, 146, 10, 11, ('#7a8b82','#576d67'), 'platter chrome')
    ring(f, RECORD, 17, 0, 146, '#6d7e77', 'platter rim')
    edge(f, RECORD, 141, 17, RECORD_Z, ('#222233','#37404a'), 'record edge')
    # Disjoint material bands on one disk. Every ring is complete before depth resolution.
    rim = 0.
    for end, color, name in [(8,'#ba544d','label'), (28,'#e78e6c','label'),
                             (31,'#f6b584','label stripe'), (38,'#ce6c5a','label'),
                             (56,'#373340','runout')]:
        ring(f, RECORD, RECORD_Z, rim, end, color, name)
        rim = end
    vinyl = lacquer('272c3d', '494553')
    grooves = lacquer('444b5e', '786e75')
    for i in range(10):
        start = 56 + i*8
        ring(f, RECORD, RECORD_Z, start, start+5.5, vinyl, 'vinyl')
        ring(f, RECORD, RECORD_Z, start+5.5, start+8, grooves, 'grooves')
    ring(f, RECORD, RECORD_Z, 136, 141, '#252c3b', 'lead-in')
    edge(f, RECORD, 5, RECORD_Z, 25, ('#a8907f','#ceb394'), 'spindle', 20)
    ring(f, RECORD, 25, 0, 5, '#f3d6a1', 'spindle', 20)
    # The arm rides over the cylinder. The bearing face is below the pivot center.
    for radius, low, high, palette in [(29,5,26,('#102c36','#253e45')), (19,26,40,('#697771','#859389'))]:
        edge(f, PIVOT[:2], radius, low, high, palette, 'bearing', 36)
        ring(f, PIVOT[:2], high, 0, radius, palette[1], 'bearing cap', 36)
    block(f, *PIVOT[:2], 40, 9, 9, 6, ('#c6a681','#715348','#66514d','#524042','#9f7b63'), 'axis collar')
    pedestal(f)
    return f


def local_arm():
    f = []
    # A squared metal beam with blue enamel and a gold longitudinal inlay.
    # x=144, z=-3 is the resting underside of the beam, not the stylus.
    block(f, -16, 0, -3, 39, 25, 19, ('#e6b87f','#bb7d5b','#845451','#9a6356','#df9f72'), 'counterweight')
    block(f, 92, 0, -3, 177, 10, 12, ('#e9d0a1','#a77c66','#745951','#826557','#c3a38a'), 'arm beam')
    block(f, 99, 0, 9, 161, 3, .55, ('#698181',)*5, 'arm inlay')
    block(f, 198, 0, -4, 35, 23, 14, ('#f1b66f','#ad6754','#8a5048','#a15d4d','#d88657'), 'headshell')
    block(f, 210, 0, -12, 22, 21, 8, ('#754b44','#54313a','#432a38','#673f3f','#884941'), 'cartridge')
    block(f, 193, 12.5, -.5, 15, 11, 3, ('#f7c686','#a45e52','#98514a','#ac6052','#e09668'), 'finger lift')
    for ids in range(4):
        base = [(211,-3,-12),(218,-3,-12),(218,3,-12),(211,3,-12)]
        f.append(((base[ids],base[(ids+1)%4],TIP), ('#ffca80','#db8e62','#e4ae78','#ffdda4')[ids], 'stylus'))
    return f


def solve(state):
    if state == 'park':
        x, z = REST_X, -3.
        target = SADDLE
    elif state == 'play':
        x, _, z = TIP
        target = (*CUE_DIRECTION, RECORD_Z)
    else:
        raise ValueError(state)
    yaw = atan2(target[1]-PIVOT[1], target[0]-PIVOT[0])
    pitch = asin((target[2]-PIVOT[2])/hypot(x,z))-atan2(z,x)
    return yaw, pitch


def pose(p, yaw, pitch):
    x,y,z = p
    h = x*cos(pitch)-z*sin(pitch)
    return (PIVOT[0]+h*cos(yaw)-y*sin(yaw), PIVOT[1]+h*sin(yaw)+y*cos(yaw),
            PIVOT[2]+x*sin(pitch)+z*cos(pitch))


def world_arm(state, pitch_offset=0.):
    yaw, pitch = solve(state)
    return [(tuple(pose(p,yaw,pitch+pitch_offset) for p in tri), color, name)
            for tri,color,name in local_arm()]


def project(p):
    x,y,z = p
    # Tilt down, then rotate the composition in its own picture plane.
    tilt, roll, scale = .78, -.15, 1.54
    v = -y*sin(tilt)-z*cos(tilt)
    return (477+scale*(x*cos(roll)-v*sin(roll)), 371+scale*(x*sin(roll)+v*cos(roll)),
            -y*cos(tilt)+z*sin(tilt))


def projected(faces):
    return [(tuple(map(project, tri)), color, name) for tri,color,name in faces]


def artwork(state):
    faces = projected(machine() + world_arm(state))
    return svg(faces)


def svg(faces):
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">',
             '''<defs>
  <linearGradient id="paper" x2=".84" y2="1" gradientUnits="objectBoundingBox">
   <stop stop-color="#ffedba"/><stop offset=".61" stop-color="#e9a86e"/><stop offset="1" stop-color="#b47570"/>
  </linearGradient>
  <radialGradient id="shade"><stop stop-color="#734753" stop-opacity=".5"/><stop offset="1" stop-color="#734753" stop-opacity="0"/></radialGradient>
  <pattern id="grain" width="7" height="11" patternUnits="userSpaceOnUse"><path d="M 2 1h1 M 5 7h1" stroke="#622f3a" opacity=".15"/></pattern>
</defs>
<!-- The empty warm table and cast shadow do not participate in the arm/record interaction. -->
<path data-component="table" fill="url(#paper)" d="M0 0H960V700H0Z"/>
<path data-component="paper grain" fill="url(#grain)" d="M0 0H960V700H0Z"/>
<!-- The old sleeve is just a paper shape on the table, outside the scene solver. -->
<g data-component="sleeve" transform="translate(20 -134) rotate(22)">
 <rect x="5" y="7" width="213" height="211" fill="#805a61" opacity=".28"/>
 <rect width="213" height="211" fill="#edc58b"/>
 <path d="M12 9H200V192H12Z" fill="#a85450"/>
 <circle cx="108" cy="118" r="59" fill="#573e52"/>
 <circle cx="108" cy="118" r="32" fill="#cd765c"/>
 <path d="M12 168H200V192H12Z" fill="#f0ae73"/>
 <path d="M20 183h47m104 0h19" stroke="#935e59"/>
</g>
<ellipse data-component="soft table shadow" cx="518" cy="430" rx="412" ry="215" transform="rotate(-9 518 430)" fill="url(#shade)"/>
<path data-component="case shadow" fill="#925f58" opacity=".27" d="M129 316 830 201 863 521 166 642Z"/>''']
    for i,(d,color,name) in enumerate(visible_regions(faces)):
        parts.append(f'<path id="fill-{i}" data-component="{name}" fill="{color}" d="{d}"/>')
    parts.append('</svg>\n')
    return '\n'.join(parts)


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
