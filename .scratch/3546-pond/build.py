#!/usr/bin/env python3
"""An oblique view into a pond. Coordinates are cel anchors; curves are generated."""
import argparse
from collections import defaultdict
from ctypes.util import find_library
from math import atan2, cos, pi, sin, sqrt
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent / 'vendor'))
from limb import raster
from vector_visibility import visible_regions

W, H = 640, 460
FISH_Z, LEAF_Z = 10, 20


def ellipse(x, y, rx, ry, angle=0, count=28):
    """A local section projected into the picture plane."""
    return [(x + rx*cos(t)*cos(angle) - ry*sin(t)*sin(angle),
             y + rx*cos(t)*sin(angle) + ry*sin(t)*cos(angle))
            for i in range(count) for t in [2*pi*i/count]]


def bezier(a, b, c, d, n=16):
    def at(t, k):
        u = 1-t
        return u**3*a[k] + 3*u*u*t*b[k] + 3*u*t*t*c[k] + t**3*d[k]
    return [(at(i/n, 0), at(i/n, 1)) for i in range(n+1)]


def stroke(points, width, taper=True):
    """An expressive ribbon, built around a centerline rather than a path outline."""
    sides = [], []
    for i, (x, y) in enumerate(points):
        a, b = points[max(i-1, 0)], points[min(i+1, len(points)-1)]
        ang = atan2(b[1]-a[1], b[0]-a[0])
        t = i/(len(points)-1)
        w = width*(.08 + .92*sin(pi*t)**.65) if taper else width
        for side, s in zip(sides, (-1, 1)):
            side.append((x - s*w*sin(ang), y + s*w*cos(ang)))
    return sides


class Cels:
    """Background marks stay below the actors; cels are solved by depth, not paint order."""
    def __init__(self):
        self.faces = []
        self.background = []

    def mark(self, name, xy, ink):
        p = ' '.join(f'{x:.3f},{y:.3f}' for x, y in xy)
        self.background.append(f'<polygon id="{name}" points="{p}" fill="{ink}"/>')

    def tri(self, name, xy, ink, z):
        self.faces.append((tuple((x, y, z) for x, y in xy), ink, name))

    def fan(self, name, rim, center, ink, z):
        for a, b in zip(rim, rim[1:] + rim[:1]):
            self.tri(name, (center, a, b), ink, z)

    def strip(self, name, sides, ink, z):
        a, b = sides
        for i in range(len(a)-1):
            self.tri(name, (a[i], b[i], a[i+1]), ink, z)
            self.tri(name, (a[i+1], b[i], b[i+1]), ink, z)

    def page(self, reverse):
        # The one intervention: offset the entire fish along the view axis, retaining x/y.
        faces = [(tuple((x, y, z + 20) for x, y, z in tri), ink, name)
                 if reverse and name.startswith('red-fish-') else (tri, ink, name)
                 for tri, ink, name in self.faces]
        ids = defaultdict(int)
        out = []
        for d, ink, name in visible_regions(faces):
            ids[name] += 1
            out.append(f'<path id="{name}-{ids[name]}" fill="{ink}" d="{d}"/>')
        opener = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
        return opener + ''.join(self.background + out) + '</svg>\n'


def arc(cx, cy, rx, ry, start, span, tilt=0, count=28):
    return [(cx+rx*cos(t)*cos(tilt)-ry*sin(t)*sin(tilt),
             cy+rx*cos(t)*sin(tilt)+ry*sin(t)*cos(tilt))
            for i in range(count+1) for t in [start + i*span/count]]


def ripples(c, name, cx, cy, radius, color, pieces, tilt=0):
    # Broken arcs leave the water still rather than filling it with whorls.
    for i, (factor, start, span) in enumerate(pieces):
        r = radius*factor
        a, b = stroke(arc(cx, cy, r, r*.34, start, span, tilt), 1.25)
        c.mark(f'{name}-{i}', a + b[::-1], color)


def water(c):
    # Uneven pool of afternoon light, from peacock blue to ink at the corners.
    c.background += ['<defs><radialGradient id="pool-light" cx="40%" cy="38%" r="71%" gradientTransform="translate(0 -.25) scale(1 1.62)"><stop stop-color="#326a70"/><stop offset=".58" stop-color="#214e58"/><stop offset="1" stop-color="#142e3e"/></radialGradient></defs>',
                     '<rect id="pond-water" width="640" height="460" fill="url(#pool-light)"/>']
    # Reflective breaks on the surface, not motion trails glued to the fish.
    for i, (x, y, length, ink) in enumerate([
        (41,72,60,'#46828a'),(226,76,77,'#47868a'),(307,52,55,'#45777f'),
        (17,224,83,'#3b717a'),(61,238,59,'#50868a'),(194,413,130,'#36646f'),
        (475,63,73,'#47747a'),(552,235,66,'#417882'),(480,265,47,'#386b75'),
        (61,350,64,'#326271'),(97,373,87,'#3d7080'),(563,413,55,'#396471'),
        (344,359,87,'#3a7279'),(419,370,40,'#497b81'),(12,428,77,'#2f5b6b')]):
        pts = bezier((x,y),(x+length*.24,y-5),(x+length*.69,y+4),(x+length,y-1), 12)
        a,b = stroke(pts, 1.4)
        c.mark(f'reflected-sky-{i}', a+b[::-1], ink)
    ripples(c,'flower-ripples',132,132,102,'#54868a',[(1,2.52,1.03),(.93,.25,1.79),(.77,.52,1.16),(1.19,.66,1.05)],-.07)
    ripples(c,'open-water-ripples',342,284,78,'#508487',[(1,.04,.95),(1.1,-.29,.62),(.73,.68,.56)],-.04)
    ripples(c,'far-surface-ripples',515,341,94,'#376775',[(1,.76,1.62),(1.12,1.22,.98),(.81,-.75,1.17)],.12)
    for i,(x,y,r) in enumerate([(206,115,3),(217,108,1.4),(494,249,2.4),(504,243,1.4),(434,82,1.8),(319,381,1.5),(308,386,2.1),(59,291,2.1),(75,286,1.2),(533,99,1.6)]):
        c.mark(f'surface-glint-{i}',ellipse(x,y,r,r*.61,.09,12),'#729f99')


def lily(c, name, cx, cy, rx, ry, tilt, split, z, colors, hero=False):
    underside, base, lit, vein = colors
    # A peltate, slightly scalloped leaf; the open radial notch exposes dark water.
    def rim(t, factor=1):
        wav = 1+.017*cos(7*t)+.013*sin(11*t)
        u, v = rx*wav*cos(t)*factor, ry*wav*sin(t)*factor
        return cx+u*cos(tilt)-v*sin(tilt), cy+u*sin(tilt)+v*cos(tilt)
    ts = [split+.29 + (2*pi-.58)*i/48 for i in range(49)]
    cleft = rim(split,.105)
    edge = [rim(t) for t in ts] + [cleft]
    center = (cx,cy)
    c.fan(name+'-rim',[(x,y+3.6) for x,y in edge],(cx,cy+3.6),underside,z)
    for i,t in enumerate(ts[:-1]):
        # Adjacent slopes carry broad green facets rather than outlining every edge.
        ink = lit if cos(t+1.65) > .34 else base
        c.tri(name+'-blade',(center,edge[i],edge[i+1]),ink,z+.12)
    for i in (0, -2):
        c.tri(name+'-blade',(center,cleft,edge[i]),base,z+.12)
    if hero:
        for j in range(8):
            t = split+.46 + j*(2*pi-.92)/7
            p = rim(t,.88)
            a = rim(t-.18,.34)
            b = rim(t-.06,.64)
            pts = bezier(center,a,b,p,10)
            c.strip(name+f'-vein-{j}',stroke(pts,1.3 if j%3==0 else .95),vein,z+.24)
        rim_light = [rim(t,.981) for t in ts if 3.5 < t < 5.7]
        c.strip(name+'-light',stroke(rim_light,1.35),'#c5c48a',z+.26)
        c.fan(name+'-stem-dimple',ellipse(cx,cy,4,2.4,tilt),center,underside,z+.31)
        # Two beads of water on the upper half of the broad leaf.
        for i,(u,v,r) in enumerate([(-42,-26,4.6),(28,-35,3.0)]):
            x,y=cx+u,cy+v
            c.fan(f'{name}-droplet-{i}',ellipse(x,y,r,r*.58,tilt),(x,y),'#487369',z+.3)
            c.fan(f'{name}-droplet-light-{i}',ellipse(x-1.1,y-.85,r*.43,r*.22,tilt),(x-1.1,y-.85),'#d2d3a0',z+.32)


def blossom(c, cx, cy):
    def petal(name, rim, color, z):
        # Centroid of a sampled convex petal lobe or anther disk.
        center = tuple(sum(p[k] for p in rim)/len(rim) for k in (0,1))
        c.fan(name, rim, center, color, z)
    # A small open water lily; split each petal along its lifted rib.
    for ring, (offset, reach, span, color, light) in enumerate([
        (.12,31,11,'#a87b81','#e1a997'),(.48,23,9,'#d49b89','#f4cbb0'),
        (.1,13,6,'#e4a784','#f2d1a3')]):
        for i in range(7):
            t = 2*pi*i/7+offset
            # Upward petals stand slightly higher than frontward petals.
            ax, ay = cos(t), .56*sin(t)
            def pt(l,w):
                return cx + l*ax-w*sin(t), cy + l*ay+w*.78*cos(t) - .24*l
            a,p = pt(1,0),pt(reach,0)
            for side, ink in ((-1,color),(1,light)):
                b, d = pt(reach*.36,side*span),pt(reach*.81,side*span*.49)
                rim = bezier(a,b,d,p,10)
                petal(f'flower-petal-{ring}-{i}-{side}',rim,ink,5+ring*.2+i*.01)
    petal('flower-gold-heart',ellipse(cx,cy-2,7,4.4,-.18,24),'#f3ce77',5.7)
    for i in range(7):
        t = 2*pi*i/7
        petal(f'flower-anther-{i}',ellipse(cx+4.5*cos(t),cy-2+2.7*sin(t),1.1,.8,0,10),'#965649',5.8)


def fish(c, name, tail, angle, length, scale, z, palette):
    belly, side, spine, fin, ray, spot, eye = palette
    def local(u,v):
        return (tail[0]+scale*(u*cos(angle)-v*sin(angle)),
                tail[1]+scale*(u*sin(angle)+v*cos(angle)))
    def bend(t):
        return -23*sin(2.9*t)+8*t
    def width(t):
        # Narrow tail root, a shoulder behind the eye, then the round snout.
        return (5*(1-t)+(sin(pi*t)**.60)*(14+24*t))*sqrt(1-t*.30) if t<1 else 0
    def station(t, ratio):
        # Ease the longitudinal section spacing at the nose so the snout rounds, not spikes.
        r=max(0,(t-.81)/.19)
        return local(length*(t+.19*(r*r-r**3)),bend(t)+ratio*width(t))
    def ribbon(key, low, high, ink, dz, a=0, b=1):
        ts=[a+(b-a)*i/30 for i in range(31)]
        c.strip(name+key,([station(t,low(t)) for t in ts],[station(t,high(t)) for t in ts]),ink,z+dz)
    # Tail rays use cross-sections of the same lobes, so they cannot stray past the fin.
    for j,s in enumerate((-1,1)):
        def fork(t,ratio):
            bend = s*32*t**1.27
            width = (2*(1-t)+12*sin(pi*t))*(.85 if j==0 else 1)
            return local(4-64*t,bend+width*ratio)
        ts=[i/24 for i in range(25)]
        c.strip(name+f'-tail-lobe-{j}',([fork(t,-1) for t in ts],[fork(t,1) for t in ts]),fin,z-.2)
        for k,ratio in enumerate((-.49,.53)):
            pts=[fork(t,ratio) for t in ts[2:22]]
            c.strip(name+f'-tail-ray-{j}-{k}',stroke(pts,.76),ray,z-.1)
    # The translucent fin shapes join actual points on the body cross section.
    for j,(t,s) in enumerate(((.66,1),(.56,-1))):
        u,v=length*t,bend(t)+s*width(t)*.55
        a,d=(u,v),(u-59,v+s*31)
        rim=bezier(a,(u+7,v+s*19),(u-22,v+s*45),d,14)
        rim+=bezier(d,(u-47,v+s*15),(u-24,v+s*5),a,14)[1:]
        c.fan(name+f'-pectoral-fin-{j}',[local(*p) for p in rim],local(u-23,v+s*17),fin,z-.3)
        for k in range(2):
            pts=bezier(local(u,v),local(u-9,v+s*(15+k*6)),local(u-34,v+s*(16+k*7)),local(u-47,v+s*(22+k*7)),11)
            c.strip(name+f'-pectoral-ray-{j}-{k}',stroke(pts,.95),ray,z-.22)
    # One continuous body volume with a broad colour turn, not bands outlining the leaf.
    zero=lambda t: -.18 + .14*sin(10*t)
    ribbon('-body',lambda t:-1,lambda t:1,side,0)
    ribbon('-back',lambda t:-1,zero,spine,.06)
    ribbon('-lit-belly',lambda t:.52+.11*sin(7*t),lambda t:1,belly,.08)
    # Koi markings follow the transverse profile. Short, tapered crests leave the silhouette quiet.
    for i, (a,b,mid,size) in enumerate([(.18,.33,-.1,.55),(.42,.60,-.39,.51),(.64,.82,.24,.37)]):
        def half(t):
            return size*sin(pi*(t-a)/(b-a))**.8 if a<t<b else 0
        ribbon(f'-marking-{i}',lambda t:mid-half(t),lambda t:mid+half(t),spot,.1,a,b)
    x,y=station(.902,-.49)
    c.fan(name+'-eye',ellipse(x,y,4.2*scale,3.4*scale,angle,16),(x,y),eye,z+.12)
    c.fan(name+'-eye-glint',ellipse(x-.9*scale,y-.9*scale,1.35*scale,1.1*scale,angle,12),(x-.9*scale,y-.9*scale),belly,z+.14)
    c.strip(name+'-gill-fold',stroke(bezier(station(.842,-.81),station(.798,-.31),station(.818,.42),station(.855,.71),13),1.2*scale),fin,z+.11)


def scene():
    c=Cels()
    water(c)
    # Small leaves and bloom hold the upper-left corner; the broad leaf is the only red-fish overlap.
    lily(c,'flower-leaf',103,153,76,37,-.17,2.6,4,('#2b565a','#477e76','#599081','#79a390'))
    lily(c,'far-leaf',171,72,45,23,-.06,5.8,4,('#2c5258','#4b7c73','#629085','#7ca194'))
    lily(c,'near-leaf',573,366,58,27,.29,4.63,4,('#253f4b','#38636a','#48737a','#66908e'))
    lily(c,'near-small-leaf',514,403,30,15,-.28,2.75,4,('#28464f','#37616b','#47727a','#66908e'))
    blossom(c,128,130)
    fish(c,'red-fish',(200,331),-.50,245,1,FISH_Z,
         ('#ffbb87','#ef7659','#b74845','#a74347','#f38766','#ffd3a0','#351f2d'))
    lily(c,'main-lily',417,169,127,65,-.12,.04,LEAF_Z,
         ('#3c6461','#709c79','#92b18a','#a8c095'),True)
    return c


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--no-raster',action='store_true',help='emit just the SVGs')
    a=p.parse_args(argv)
    if not a.no_raster:
        missing=[lib for lib in ('rsvg-2','cairo','gobject-2.0') if not find_library(lib)]
        # The vendored renderer calls Cairo inside asserts; -O would skip those calls.
        if not __debug__:
            p.exit(1, 'CPU rasterizer requires Python assertions (do not use -O)\n')
        if missing:
            p.exit(1,'CPU rasterizer unavailable: '+', '.join(missing)+'\n')
    c=scene()
    # Stage both pictures; an unavailable rasterizer must not publish a partial pair.
    a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.out) as temp:
        stage=Path(temp)
        for mode in ('artwork','control'):
            svg=c.page(reverse=(mode=='control'))
            (stage/f'{mode}.svg').write_text(svg,encoding='utf8')
            if not a.no_raster:
                try:
                    raster(svg,stage/f'{mode}.png',W,H)
                except (OSError,AssertionError) as exc:
                    p.exit(1,f'CPU rasterizer failed: {exc}\n')
        for path in sorted(stage.iterdir()):
            path.replace(a.out/path.name)


if __name__=='__main__':
    main()
