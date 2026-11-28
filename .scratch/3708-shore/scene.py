"""A sunrise shore, generated from supports, contours and projected depth.

No assets. `render(variant, svg, png)` is the handoff entry point.
"""
from dataclasses import dataclass
import math
from pathlib import Path
from random import Random
import sys

# Use the same checkout's shared authoring toolkit; never a per-scene fork.
TOOLKIT = Path(__file__).resolve().parents[1] / '3567-transfer' / 'toolkit'
sys.path.insert(0, str(TOOLKIT))
from vector_visibility import visible_regions
from limb import raster

W, H = 1080, 720
TAU = 2 * math.pi


@dataclass(frozen=True)
class State:
    # Pose in the orthographic drawing plane, before visibility.
    hand_tip: tuple[float, float]
    advance: tuple[float, float] = (0, 0)


STATES = {
    'original': State(hand_tip=(680, 541)),
    'edited': State(hand_tip=(602, 556), advance=(133, 48)),
}


def add(p, q):
    return p[0] + q[0], p[1] + q[1]


def scale(p, t):
    return p[0] * t, p[1] * t


def mix(a, b, t):
    return add(scale(a, 1 - t), scale(b, t))


def cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def cubic(a, b, c, d, t):
    return mix(mix(mix(a,b,t), mix(b,c,t), t), mix(mix(b,c,t), mix(c,d,t), t), t)


def spline(knots, *, closed=False, count=7, gain=.82):
    """Uniform smooth joins between semantic landmarks; linear end tangents."""
    out = []
    n = len(knots)
    for i in range(n if closed else n-1):
        p = knots[(i-1) % n] if i or closed else knots[i]
        a, b = knots[i], knots[(i+1) % n]
        q = knots[(i+2) % n] if i+2 < n or closed else b
        c = mix(a, add(a, add(b, scale(p, -1))), gain/6)
        d = mix(b, add(b, add(a, scale(q, -1))), gain/6)
        out.extend(cubic(a,c,d,b,j/count) for j in range(count))
    return out if closed else out+[knots[-1]]


def ellipse(center, rx, ry, angle=0, n=72):
    co, si = math.cos(angle), math.sin(angle)
    return [add(center, (rx*math.cos(t)*co - ry*math.sin(t)*si,
                         rx*math.cos(t)*si + ry*math.sin(t)*co))
            for t in (i*TAU/n for i in range(n))]


def capsule(points, widths, softness=.85):
    """Build a complete taper from a limb axis; width entries are half-widths."""
    sides = [[], []]
    for i, (p, w) in enumerate(zip(points, widths, strict=True)):
        a, b = points[max(0,i-1)], points[min(i+1,len(points)-1)]
        dx, dy = b[0]-a[0], b[1]-a[1]
        normal = scale((-dy, dx), w/math.hypot(dx, dy))
        sides[0].append(add(p, normal))
        sides[1].append(add(p, scale(normal, -1)))
    return spline(sides[0] + sides[1][::-1], closed=True, count=6, gain=softness)


def pd(points, closed=False):
    return 'M'+' L'.join(f'{x:.3f} {y:.3f}' for x, y in points)+(' Z' if closed else '')


def path(data, fill, **attrs):
    options = ' '.join(f'{k.replace("_", "-")}="{v}"' for k,v in attrs.items())
    return f'<path d="{data}" fill="{fill}" {options}/>'


def ink(points, color, width, opacity=1):
    return path(pd(points), 'none', stroke=color, stroke_width=width,
                stroke_linejoin='round', stroke_linecap='round', opacity=opacity)


def oval(p, r, s, color, opacity=1, roll=0):
    x, y = p
    return (f'<ellipse cx="{x:.3f}" cy="{y:.3f}" rx="{r:.3f}" ry="{s:.3f}" '
            f'fill="{color}" opacity="{opacity:.3f}" transform="rotate({roll} {x:.3f} {y:.3f})"/>')


def group(name, items):
    return f'<g id="{name}">\n'+ '\n'.join(items)+'\n</g>\n'


def triangulate(poly):
    """Ear-clip an intact clockwise or counterclockwise simple silhouette."""
    work = list(poly)
    if sum(a[0]*b[1] - a[1]*b[0] for a,b in zip(work,work[1:]+work[:1])) < 0:
        work.reverse()
    while len(work) > 3:
        for i, b in enumerate(work):
            a, c = work[i-1], work[(i+1)%len(work)]
            if cross(a,b,c) <= 1e-7:
                continue
            if any(cross(a,b,p)>-1e-7 and cross(b,c,p)>-1e-7 and cross(c,a,p)>-1e-7
                   for p in work if p not in (a,b,c)):
                continue
            yield a,b,c
            del work[i]
            break
        else:
            raise ValueError('silhouette not simple or contains duplicate points')
    yield tuple(work)


SHORE = ((974, 244), (895, 268), (621, 355), (387, 743))
SHELL = (475, 449)


def strand(t, displacement=0):
    """Follow the full shoaling edge, with transverse displacement in x."""
    x,y = cubic(*SHORE, t)
    return x+displacement, y


def shore_span(offset):
    return [strand(i/110, offset(i/110)) for i in range(111)]


def ribbon(faces, start, end, style, name, width, drift, step=84):
    """A single complete water ribbon, split into projected mesh strips."""
    ts = [start + (end-start)*i/step for i in range(step+1)]
    left = [strand(t, drift(t)-width(t))+(0,) for t in ts]
    right = [strand(t, drift(t)+width(t))+(0,) for t in ts]
    for a,b,c,d in zip(left,left[1:],right[1:],right):
        faces.extend([((a,b,c),style,name), ((a,c,d),style,name)])


def svg_defs(sand, water):
    gradients = {
        'early-air': ((0, 0, 0, 1), [(0,'#697d8f'),(.51,'#c69991'),(.83,'#f5b89b'),(1,'#ffe2ac')]),
        'sound': ((0, 0, .12, 1), [(0,'#9e8e88'),(.13,'#677e83'),(.54,'#3f7779'),(1,'#245557')]),
        'sand': ((.68, 0, .3, 1), [(0,'#ac8278'),(.45,'#dcac8e'),(1,'#efc598')]),
        'dawn-disc': ((0, 0, 0, 1), [(0,'#fff0b2'),(1,'#fadd9f')]),
        'wash': ((1, 0, 0, 1), [(0,'#ffe4b9'),(.5,'#f1d2a2'),(1,'#9fbfa5')]),
    }
    out = []
    for name, ((x1,y1,x2,y2), stops) in gradients.items():
        palette = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)
        out.append(f'<linearGradient id="{name}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{palette}</linearGradient>')
    out.extend([f'<clipPath id="sand-mask">{path(sand,"black")}</clipPath>',
                f'<clipPath id="sea-mask">{path(water,"black")}</clipPath>',
                '<clipPath id="sky-mask"><rect width="1080" height="244"/></clipPath>'])
    return out


def world(sand, water, state):
    """Three scales of detail: sky bands, long ripples, tiny paper grain."""
    rng = Random(3411)
    horizon = 245
    dawn = (320,222)
    sky = [f'<rect width="{W}" height="{horizon}" fill="url(#early-air)"/>',
           oval(dawn, 82, 64, '#ffdba1',.1), oval(dawn, 50, 50, 'url(#dawn-disc)')]
    # Small hand-cut strata of clouds; their open spaces leave the east bright.
    for i, (x,y,L,h) in enumerate([(149,83,202,6),(96,99,130,3),(764,102,305,8),
                                  (835,114,150,3),(523,144,169,4),(717,169,228,3),
                                  (202,201,247,3),(241,223,207,2)]):
        pts = [(x-L*.5,y),(x-L*.27,y-h*.4),(x+L*.14,y-h*.73),
               (x+L*.5,y),(x+L*.31,y+h*.25),(x-L*.2,y+h*.47)]
        sky.append(path(pd(spline(pts,closed=True),True), '#f4ceb2', opacity=.22 if i<6 else .54))
    # Two distant spits taper into the same low horizon; the sun remains clear.
    for x,y,length,h,c in [(-18,245,226,26,'#a08e89'),(738,245,370,19,'#aa9288')]:
        pts=[(x+length*u,y-h*v) for u,v in [(0,.1),(.14,.87),(.33,.73),(.51,.38),(.7,.29),(.88,.16),(1,0)]]
        if x>0:
            pts = [(2*x+length-q,y) for q,y in pts]
        sky.append(path(pd(spline(pts)+[(pts[-1][0],246),(pts[0][0],246)],True),c))

    sea = [f'<rect y="244" width="{W}" height="{H-244}" fill="url(#sound)"/>']
    # Broken, staggered glints widen below the low sun; none are mirror rays.
    for i in range(73):
        u = (i/72)**1.5
        y = 249+u*177+rng.uniform(-1.2,1.2)
        x = dawn[0] + rng.uniform(-1,1)*(23+u*82) - 31*u
        length = rng.uniform(4,31)*(1+.39*u)
        sea.append(ink([(x-length*.5,y),(x+length*.5,y-rng.uniform(.0,.9))],
                       '#ffd1a4', rng.uniform(.65,1.55)+.55*u, round(.19+.65*(1-u),2)))
    # Depth perspective increases separation and amplitude of open-water tracks.
    for i in range(145):
        u = rng.random()**1.6
        y = 251+u*470
        x = rng.uniform(-45,W+45)
        length = rng.uniform(10,74)*(1+.35*u)
        amp = rng.uniform(.1,4)*u
        knots = [(x-length/2,y+amp*.1),(x-length*.18,y-amp*.63),(x+length*.13,y-amp),
                 (x+length*.5,y-amp*.23)]
        sea.append(ink(spline(knots), rng.choice(['#b8cbc1','#8ab3a9','#294e55','#bfd6c4']),
                       round(.55+u*rng.uniform(0,1.8),2), round(rng.uniform(.13,.47),2)))

    beach = [path(sand,'url(#sand)')]
    # Wet sand band receives the narrow foam ridge; it is not an inland contour.
    for n, color, opacity in [(80,'#8b776e',.15),(43,'#8c7068',.23),(22,'#766461',.22)]:
        pts = shore_span(lambda t: -2) + shore_span(lambda t: (t**.67)*(n+5*math.sin(7*t)))[::-1]
        beach.append(path(pd(pts,True),color,opacity=opacity))
    for i in range(112):
        t = rng.uniform(.08,1)
        offset = rng.uniform(6,301)*(t**.66)
        x,y = strand(t, offset)
        length = rng.uniform(2,15)*(t+.22)
        beach.append(ink([(x-length*.5,y+length*.24),(x+length*.5,y-length*.18)],
                         rng.choice(['#966e64','#f4d0a8','#805d61']),
                         round(rng.uniform(.64,1.36),2),round(rng.uniform(.14,.50),2)))
    # Sparse foreground shell fragments and low pebbles, not narrative objects.
    for x,y,r,k in [(855,560,6,0),(890,588,9,1),(873,601,3,0),
                    (752,641,5,0),(785,664,9,1),(1019,504,5,1),(950,483,3,0),
                    (594,676,4,1),(618,661,3,0),(852,563,2,1)]:
        beach.extend([oval((x+3,y+2),r*1.06,r*.29,'#895e55',.32,-16),
                      oval((x,y),r,r*.34,'#8e7369' if k else '#ecc1a5',.89,-18),
                      ink([(x-r*.55,y),(x+r*.12,y-r*.33)],'#f4d1a3',.85,.7)])
    # The wet flipper casts a short soft-edged contact print, not a detached shadow.
    hx,hy = add(state.hand_tip, state.advance)
    if any(state.advance):
        for j in range(3):
            beach.append(oval((hx-13+j*2,hy-2+j*2),27-j*4,5-j*.8,'#71574d',.23,23))
        for dx, dy, n in [(-6,9,12),(-2,13,9),(7,11,6)]:
            beach.append(ink([(hx+dx-n,hy+dy-3),(hx+dx,hy+dy)],'#8b6d5d',1.3,.44))
    else:
        for j in range(3):
            beach.append(oval((hx-20+j*3,hy+5+j),39-j*6,9-j*1.8,'#705951',.14,15))
            beach.append(oval((hx+5+j,hy+3+j),13-j*2,3.3-j*.51,'#77594f',.19,12))

    grain = []
    for i in range(6400):
        x,y = rng.uniform(0,W), rng.uniform(0,H)
        c = ('#fdf0c6' if i%2 else '#544648')
        r = rng.uniform(.23,.84)
        grain.append(oval((x,y),r,r*rng.uniform(.42,.84),c,rng.uniform(.06,.23),-7))
    return [f'<g clip-path="url(#sky-mask)">{group("first-light",sky)}</g>',
            f'<g clip-path="url(#sea-mask)">{group("open-water",sea)}</g>',
            f'<g clip-path="url(#sand-mask)">{group("wet-and-dry-sand",beach)}</g>',
            group('paper-grain',grain)]


def animal(state):
    """Author each complete part; no cutouts for where it passes under the carapace."""
    shell, foot = SHELL, state.hand_tip
    rim = ellipse(shell, 128, 72, -.13)
    belly = ellipse(add(shell, (24, 33)), 113, 48, -.19)
    neck = capsule([(554,453),(588,436),(615,416),(647,411),(669,414)], [29,22,22,24,11])
    if any(state.advance):
        # Bent and compact above the bank; the palm flattens at the loaded end.
        near = capsule([(481,470),(522,489),(543,516),(564,540),
                        (591,550),foot], [27,30,24,17,12,3])
    else:
        near = capsule([(481,470),(526,487),(568,501),mix((568,501),foot,.63),foot], [27,31,24,16,2.1])
    far = capsule([(552,435),(563,404),(585,390),(611,374)], [18,15,9,2.3])
    hind = capsule([(418,458),(379,450),(346,449),(324,466)], [18,18,12,2.7])
    tail = capsule([(399,466),(371,473),(345,480)], [14,10,1.9])
    return [
        ('sea-side-front-flipper','#626c58',far,5),
        ('tail','#404c40',tail,6),
        ('rear-flipper','#69725b',hind,7),
        ('plastron','#665448',belly,11),
        ('warm-head','#87916c',neck,12),
        ('land-side-front-flipper','#758269',near,15),
        ('carapace','#533e39',rim,20),
    ]


def scale_links(origin, extent, radius, seed, count):
    """Grouped rows of scale tints, with an evolving support direction."""
    rng = Random(seed)
    items=[]
    for i in range(count):
        for j in range(3):
            u=(i+.26*j)/count
            x,y=mix(origin,extent,u)
            x+=j*3+rng.uniform(-2.5,2.5)
            y+=(j-1)*radius*1.38+rng.uniform(-1,1)
            r=radius*rng.uniform(.53,.89)*(1-.43*u)
            items.append(oval((x,y),r,r*.62,rng.choice(['#d3bd87','#b69b77','#424f42','#536351']),.54,21))
    return items


def animal_ink(state):
    """Detail is clipped by geometric support; shell pattern is UV-like radial geometry."""
    x0,y0 = SHELL
    hx,hy = state.hand_tip
    details = {
        'sea-side-front-flipper':[ink(spline([(553,420),(571,400),(590,387),(607,377)]),'#b7a77d',2.1,.67)],
        'rear-flipper':[ink(spline([(391,440),(373,442),(352,449),(333,460)]),'#afab7e',3,.74)] +
                        scale_links((352,453),(399,441),6,17,7),
        'tail':[ink([(355,477),(376,473)],'#bda380',1.5,.42)],
        'plastron':[ink(spline([(410,484),(471,511),(518,507),(562,487)]),'#ad9975',4,.52)],
        'land-side-front-flipper':[
            path(pd(spline([(482,484),(545,495),(595,511),(hx-5,hy),(hx-25,hy+17),(551,539),(477,500)],closed=True),True),'#425447',opacity=.62),
            ink(spline([(522,467),(563,478),(603,501),(hx-6,hy-2)]),'#bfc296',2.8,.78),
            ink(spline([(520,478),(563,488),(594,508),(hx-13,hy-1)]),'#a0a580',3.4,.82),
            ]+scale_links((540,486),(hx-9,hy-1),8,35,13)+scale_links((550,502),(hx-24,hy-1),7,86,11),
        'warm-head':[
            path(pd(spline([(564,453),(599,438),(632,431),(663,426),(676,429),(646,446),(580,471)],closed=True),True),'#c4a587'),
            path(pd(spline([(579,432),(612,402),(643,388),(661,394),(672,404),(632,404),(606,422)],closed=True),True),'#a4a27b'),
            ink(spline([(570,441),(604,421),(628,396),(648,394),(661,401)]),'#d6c294',3.0,.79),
            ink(spline([(664,421),(652,427),(640,428),(627,426)]),'#525346',2.5,.96),
            oval((664,413),2.3,1.4,'#515045',1,-15),
            oval((642,412),10.5,6.8,'#443f39',.76,-23),
            oval((644,411),6.5,6.7,'#2b3433'),
            oval((645.6,408.9),1.8,1.5,'#fdecbd'),
        ]+scale_links((580,435),(625,413),6,16,6),
    }
    if any(state.advance):
        details['land-side-front-flipper'] = [
            path(pd(spline([(511,479),(548,502),(558,533),(586,548),(605,559),
                            (574,571),(528,550),(503,508)],closed=True),True),'#455648',opacity=.68),
            ink(spline([(522,476),(550,497),(562,524),(586,539),(599,551)]),'#c1bf93',3.2,.83),
            ink(spline([(526,493),(542,511),(549,529),(570,548),(597,555)]),'#a5a985',2.3,.86),
        ]+scale_links((533,506),(552,532),6.1,35,5)+scale_links((558,541),(588,551),5.2,86,5)
    # Curved scutes radiate around an upper dorsal hub, following the shield.
    def uv(r, t):
        rot=-.13
        u,v=r*118*math.cos(t),r*64*math.sin(t)
        return x0+u*math.cos(rot)-v*math.sin(rot),y0+u*math.sin(rot)+v*math.cos(rot)-4

    def arc(r,a,b,n=19):
        return [uv(r,a+(b-a)*i/n) for i in range(n+1)]

    carapace=[path(pd(ellipse((x0,y0-4),123,67,-.13),True),'#a56c53'),
              path(pd(ellipse((x0,y0-6),117,62,-.13),True),'#6e5346'),
              ink(arc(1.035,3.35,5.78,40),'#dfa888',3.4,.91),
              ink(arc(1.012,.04,2.81,38),'#c3896b',2.1,.81)]
    palette=['#997052','#8b5c4a','#946b50','#9a7158','#b28060','#bd8e66','#b18263','#a67556']
    for i,c in enumerate(palette):
        a=i*TAU/8+.11
        b=(i+1)*TAU/8+.11
        mid=(a+b)*.5
        landmarks=[uv(.358,a+.036),uv(.57,a+.053),uv(.83,a+.023),uv(.988,a+.042),
                   uv(1.006,mid),uv(.988,b-.042),uv(.82,b-.025),uv(.58,b-.055),
                   uv(.36,b-.036),uv(.355,mid)]
        carapace.append(path(pd(spline(landmarks,closed=True),True),c))
        for factor, opacity in [(.63,.32),(.78,.52),(.9,.73)]:
            pts = [mix(uv(.47,mid),p,factor) for p in arc(.97,a+.16,b-.14,12)]
            carapace.append(ink(pts,'#dcbc8c' if i>=4 else '#63493e',1.23,opacity))
    # A longitudinal chain of flattened shields breaks the radial symmetry.
    for j, (u,v,a,b,c) in enumerate([(-.48,.08,.245,.234,'#9f7459'),
                                      (-.1,-.04,.25,.3,'#bc8b63'),
                                      (.31,-.13,.248,.26,'#aa7b5c')]):
        def local(dx,dy):
            px,py=u+a*dx,v+b*dy
            return uv(math.hypot(px,py),math.atan2(py,px))
        pts=spline([local(*p) for p in [(-1,0),(-.64,-.75),(.29,-1),(.99,-.42),
                                        (.86,.4),(.27,.92),(-.68,.75)]],closed=True)
        carapace.extend([path(pd(pts,True),c,stroke='#735345',stroke_width=2.7),
                          ink(spline([local(-.79,-.05),local(-.53,-.61),local(.24,-.81),local(.61,-.57)]),
                              '#d5ab7d',1.55,.81)])
    # Edge scutes and little nicks follow the dome; details aren't geometry outlines.
    for i in range(23):
        t=i*TAU/23+.16
        carapace.append(ink([uv(1.025,t),uv(1.07,t+.015)],'#5e453c',1.25,.72))
    rng=Random(518)
    for i in range(95):
        p=uv(rng.uniform(.33,.98),rng.uniform(0,TAU))
        carapace.append(oval(p,rng.uniform(.32,1.48),rng.uniform(.3,.83),
                             '#efd4a3' if i%3 else '#513e39',.35,-20))
    details['carapace']=carapace
    return details


def picture(state):
    border = shore_span(lambda t:0)
    sand = pd(border+[(W,H+40),(W,shore_span(lambda t:0)[0][1])],True)
    water = pd([(0,244),border[0]]+border[1:]+[(0,H+40)],True)
    defs = svg_defs(sand,water)
    content = world(sand,water,state)
    faces=[]
    # In the visibility pass ribbons and the turtle compete for the same pixels.
    def amplitude(t):
        return t**.65

    ribbon(faces,.045,1,'url(#wash)','breaking-rim',lambda t:(1.4+2.5*t+1.6*math.sin(51*t)**2)*amplitude(t),
           lambda t:(-4+3.3*math.sin(19*t)+2.6*math.sin(52*t))*amplitude(t))
    ribbon(faces,.105,.89,'#a8c6b4','receiving-water',lambda t:(.77+t+1.1*math.sin(42*t)**2)*amplitude(t),
           lambda t:(-23+8*math.sin(16*t)+2.9*math.sin(43*t))*amplitude(t))
    ribbon(faces,.49,.98,'#d0cfab','foam-echo',lambda t:.85+1.55*math.sin(56*t)**2,
           lambda t:(-48+8*math.sin(26*t))*amplitude(t),53)
    anatomy=animal(state)
    for name,color,outline,z in anatomy:
        if any(state.advance):
            outline = [add(p,state.advance) for p in outline]
        faces.extend((tuple((x,y,z+.013*x-.009*y) for x,y in face),color,name)
                     for face in triangulate(outline))
    regions = {name:(d,color) for d,color,name in visible_regions(faces)}
    for name in ('breaking-rim','receiving-water','foam-echo'):
        d,color=regions[name]
        content.append(path(d,color,id=name,opacity=.93 if name=='breaking-rim' else .78))
    # Keep the original tide pattern fixed; the moved turtle still paints over it.
    rnd = Random(290)
    foam=[]
    for i in range(145):
        t = rnd.uniform(.18,1.0)
        p = strand(t,-1-rnd.uniform(3,37)*t)
        if ((p[0]-SHELL[0])/135)**2 + ((p[1]-SHELL[1])/79)**2 > 1.17:
            r=rnd.uniform(.65,3.3)*t**.53
            foam.append(oval(p,r,r*.43,'#d7d8b4',rnd.uniform(.24,.79),-31))
    content.append(group('aerated-water',foam))
    # Cast shadow and small breaking wake lie under the visible animal, not on the shell.
    contact = []
    if any(state.advance):
        # A low sun projects the lifted front to the landward side. The closer
        # inner umbra starts immediately beneath the plastron and planted arm.
        ground = []
        for j in range(5):
            ground.append(oval((642+j*3,554+j),123-j*9,19-j*1.9,'#78594f',.13,7))
        for j in range(4):
            ground.append(oval((628+j*2,564+j),63-j*6,9-j*1.2,'#684d45',.2,-8))
            ground.append(oval((729+j*1.7,478+j*.9),57-j*5,9-j*1.2,'#7d6355',.086,1))
        contact.append(f'<g clip-path="url(#sand-mask)">{group("bank-shadow",ground)}</g>')
        wake = [((489,526),54,13,.35,2.87,2.1),((472,527),64,21,1.01,3.15,1.36),
                ((503,518),68,19,1.41,2.90,1.15),((496,507),52,15,3.26,3.97,1.3)]
        flecks = [(421,518,1.7),(438,516,2.3),(435,537,1.1),(459,536,1.2),(456,502,1.7)]
    else:
        for j in range(5):
            contact.append(oval((487+2*j,498+2*j),133-7*j,18-2*j,'#293b36',.15,3))
        wake = [((398,482),99,23,.19,2.94,2.4),((384,484),112,32,1.01,3.15,1.5),
                ((416,472),113,35,1.41,2.83,1.15),((429,463),116,28,3.26,3.97,1.75)]
        flecks = [(298,479,2),(312,471,2.6),(293,492,1.3),(306,487,1.2),(327,451,1.85),
                  (540,502,2.9),(554,507,2.7),(571,499,1.35),(581,497,1.7),(595,508,2.1)]
    wet = []
    for c,rx,ry,a,b,w in wake:
        q=[add(c,(rx*math.cos(t),ry*math.sin(t))) for t in (a+(b-a)*i/41 for i in range(42))]
        wet.append(ink(q,'#a9cbb9',w,.63))
    for x,y,r in flecks:
        wet.append(oval((x,y),r,r*.67,'#c7d5b5',.78,-17))
    if any(state.advance):
        contact.append(f'<g clip-path="url(#sea-mask)">{group("rear-wake",wet)}</g>')
    else:
        contact.extend(wet)
    content.append(group('displaced-water-and-weight',contact))
    decorated=animal_ink(state)
    for name,color,_,_ in anatomy:
        d,_=regions[name]
        # A clip derived from the same fragment collection governs all ink on the part.
        clip=f'visible-{name}'
        defs.append(f'<clipPath id="{clip}">{path(d,"black")}</clipPath>')
        ink_items = decorated[name]
        if any(state.advance):
            dx,dy = state.advance
            ink_items = [f'<g transform="translate({dx} {dy})">', *ink_items, '</g>']
        content.append(group(name,[path(d,color),f'<g clip-path="url(#{clip})">',*ink_items,'</g>']))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n'
            +'<defs>\n'+'\n'.join(defs)+'</defs>\n'+'\n'.join(content)+'</svg>\n')


def render(variant, svg, png):
    """Rebuild named state into caller-supplied paths (str or pathlib.Path)."""
    state=STATES[variant]
    output=picture(state)
    Path(svg).write_text(output,encoding='utf-8')
    raster(output, png, W, H)
