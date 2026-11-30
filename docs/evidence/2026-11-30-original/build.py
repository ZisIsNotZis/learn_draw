#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Construct a small editorial illustration from joints, supports and attachments."""
from argparse import ArgumentParser
from collections import Counter
import json
import math
from pathlib import Path
import sys

# -I removes the script directory; explicitly admit only this kit's two modules.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from construction import (Component, LimbParameters, Point, SupportFrame,
                          component_faces, construct_limb, taper_profile,
                          _inside, _on_boundary)
from vector_visibility import visible_fragments, _compound_path

W, H = 960, 680
INK, PAPER = '#202d38', '#f8eedb'
MOSS, SAGE = '#357457', '#7ea960'
BLUE, DARK_BLUE, LIGHT_BLUE = '#356981', '#25495f', '#70a8af'
OVERALL, RED_SHADOW, RED_LIGHT = '#cc633f', '#9e483b', '#ea8860'
SKIN, SHADE = '#c27c57', '#a46049'


def P(x, y):
    return Point(x, y)


def mix(a, b, t):
    return a + (b-a).scale(t)


def norm(p):
    return p.scale(1/math.hypot(p.u, p.v))


def normal(p):
    return P(-p.v, p.u)


def ellipse(c, rx, ry, angle=0, n=32):
    u = P(math.cos(angle), math.sin(angle))
    v = normal(u)
    return tuple(c+u.scale(rx*math.cos(t*math.tau/n))+v.scale(ry*math.sin(t*math.tau/n))
                 for t in range(n))


def bezier(a, b, c, d, n=12):
    return tuple(a.scale((1-t)**3)+b.scale(3*t*(1-t)**2)+c.scale(3*t*t*(1-t))+d.scale(t**3)
                 for t in (i/n for i in range(n+1)))


def path(points, close=False):
    return 'M'+' L'.join(f'{p.u:.3f},{p.v:.3f}' for p in points)+(' Z' if close else '')


def rounded_sweep(joints, radii):
    """Round the knee around its authored joint, then taper widths along that route."""
    a, b, c = joints
    t0, t1 = norm(b-a), norm(c-b)
    turn = math.atan2(t0.u*t1.v-t0.v*t1.u, t0.u*t1.u+t0.v*t1.v)
    tangent = math.tan(abs(turn)/2)
    length = lambda p: math.hypot(p.u,p.v)
    trim = min(48*tangent, .84*length(b-a), .84*length(c-b))
    radius = trim/tangent
    if radius <= radii[1]:
        raise ValueError('knee sweep radius cannot contain its cross section')
    e, f = b-t0.scale(trim), b+t1.scale(trim)
    center = e+normal(t0).scale(math.copysign(radius,turn))
    theta = math.atan2(e.v-center.v,e.u-center.u)
    middle = tuple(center+P(math.cos(theta+turn*i/12),math.sin(theta+turn*i/12)).scale(radius) for i in range(13))
    spine = (a, mix(a, e, .52), *middle, mix(f, c, .60), c)
    widths = [radii[0], taper_profile(.52, radii[0], radii[1]),
              *(radii[1] for _ in middle), taper_profile(.60, radii[1], radii[2]), radii[2]]
    sides = [normal(norm(spine[min(i+1,len(spine)-1)]-spine[max(0,i-1)])).scale(r)
             for i,r in enumerate(widths)]
    return tuple([p+d for p,d in zip(spine,sides)] + [p-d for p,d in reversed(list(zip(spine,sides)))])


def band(a, b, r0, r1):
    n = normal(norm(b-a)); return (a+n.scale(r0), b+n.scale(r1), b-n.scale(r1), a-n.scale(r0))


class Scene:
    def __init__(self):
        self.parts = []
        self.notes = {}
        self.ink = {}
        self.links = []
        self.by_name = {}
        self.joints = {}

    def plate(self, name, intent, points, z, color, tilt=(0.,0.)):
        if name in self.notes:
            raise ValueError(f'duplicate component: {name}')
        support = SupportFrame(name+'-plane', name, (0.,0.,z), (1.,0.,tilt[0]), (0.,1.,tilt[1]))
        self.parts.append(Component(name, intent, support, tuple(points), color))
        self.notes[name] = intent
        self.by_name[name] = self.parts[-1]

    def detail(self, owner, name, intent, points, color, width=0):
        d = path(points, not width)
        brush = f'fill="none" stroke="{color}" stroke-width="{width}"' if width else f'fill="{color}"'
        self.ink.setdefault(owner, []).append(
            f'<!-- {intent} --><path id="{name}" d="{d}" {brush}/>')

    def link(self, first, second, point, label, front):
        """Certify projected contact with both generated outlines; no claim of solid collision."""
        for name in (first, second):
            contour = self.by_name[name].outline
            if not (_inside(point,contour) or _on_boundary(point,contour)):
                raise ValueError(f'{label}: contact point misses {name}: {xy(point)}')
        self.links.append({'from':first, 'to':second, 'at':xy(point), 'intent':label,
                           'front_at_contact':front})


def xy(a): return [round(a.u, 4), round(a.v, 4)]


def boot(s, name, ankle, z, scale):
    # Toe and heel are derived from the ankle socket, not independently registered.
    def at(x, y): return ankle+P(x*scale, y*scale)
    heel, lip, toe, ball = at(-23, 31), at(19, -8), at(66, 29), at(33, 17)
    s.plate(name, 'flat rubber boot follows the ankle down to the floor',
            (at(-20,-8),lip,at(21,10),*bezier(ball,at(47,20),at(64,16),toe,9),
             at(66,33),heel,at(-24,23)), z, INK)
    s.detail(name,name+'-sole','strip and toe wrap articulate the rubber sole',
             (at(-22,25),at(63,25),at(67,34),at(-24,34)), DARK_BLUE)
    s.detail(name,name+'-cuff','thin light on the boot cuff', (at(-19,1),at(18,1)), '#5d7681', 2.2)


def gardener(s, grip):
    hip = P(280,432)
    near_knee, near_ankle = P(400,441), P(351,569)
    far_knee, far_ankle = P(224,489), P(258,574)
    boot(s,'far-boot',far_ankle,11,.82)
    s.plate('far-trouser','folded rear leg drops toward the heel',
            rounded_sweep((hip+P(-13,6),far_knee,far_ankle),(31,24,17)),12, RED_SHADOW)
    s.detail('far-trouser','far-fold','crease follows the folded knee',
             bezier(P(236,474),P(217,487),P(227,505),P(232,519)), '#743d3a', 3)
    boot(s,'near-boot',near_ankle,16,1)
    s.plate('near-trouser','foreground knee folds right and comes back toward its boot',
            rounded_sweep((hip+P(-5,4),near_knee,near_ankle),(37,32,18)),21, OVERALL)
    s.detail('near-trouser','leg-light','crease plane catches light above the bent knee',
             bezier(P(281,424),P(314,398),P(398,402),P(418,438)) +
             bezier(P(418,438),P(384,420),P(342,446),P(281,424))[1:], RED_LIGHT)
    s.detail('near-trouser','knee-fold','short fabric fold expresses the bend',
             bezier(P(385,453),P(397,453),P(398,466),P(392,479)), RED_SHADOW, 3)
    s.detail('near-trouser','rolled-hem','trouser leg ends in a rolled cuff',band(P(333,551),P(369,557),5,5),RED_SHADOW)
    collar = P(314,285)
    s.plate('shirt','lean from hip to collar sends weight forward',
            bezier(P(222,412),P(226,365),P(259,306),collar)+
            bezier(collar,P(350,277),P(376,303),P(352,342))[1:]+
            bezier(P(352,342),P(324,371),P(324,413),P(296,443))[1:]+(P(243,454),),
            28, '#e5b460')
    s.detail('shirt','shirt-shadow','warm shadow rounds the back under the elbow',
             bezier(P(251,341),P(240,388),P(259,410),P(308,406)) + (P(316,450),P(213,459)), '#ca8e4b')
    s.plate('bib','wide bib joins at the hip and rises into workwear straps',
            (P(231,387), P(270,389), P(284,350), P(325,358), P(310,424), P(306,452),
             P(266,469), P(224,441)),30,OVERALL)
    s.detail('bib','work-pocket','square workwear pocket follows the lean',
             (P(275,390),P(303,397),P(295,418),P(273,414)),RED_LIGHT)
    s.detail('bib','pocket-top','open edge of the workwear pocket',(P(277,394),P(299,399)),RED_SHADOW,2.5)
    s.plate('strap','diagonal bib strap lives on the front shoulder',
            band(P(284,351),P(309,300),7,7),31,OVERALL)
    s.detail('strap','strap-button','round metal stud at the bib joint',ellipse(P(285,347),3.8,3.8,n=12), '#ffcd83')

    s.plate('neck','forward neck meets the collar and turns the gaze right',
            band(P(345,249),collar+P(-2,24),15,17),26,SHADE)
    head = P(337,224)
    # The profile goes from forehead to nose, lips and chin in named facial landmarks.
    s.plate('face','right-facing profile with cheek and jaw',
            bezier(head+P(-34,21),head+P(-54,-26),head+P(3,-49),head+P(38,-22))+
            (head+P(41,1),head+P(55,13),head+P(45,19),head+P(46,26),head+P(42,31))+
            bezier(head+P(42,31),head+P(44,48),head+P(27,51),head+P(10,44))[1:]+(head+P(-23,32),),
            39,SKIN)
    s.detail('face','face-light','brow and front cheek catch late light',
             (head+P(18,-22),head+P(41,-28),head+P(57,15),head+P(36,24),head+P(16,12)), '#d99162')
    s.detail('face','eye','eyelid points to the can and plant',
             bezier(head+P(24,1),head+P(28,3),head+P(32,5),head+P(36,3)),INK,2.5)
    s.detail('face','pupil','small pupil under the lowered eyelid',
             ellipse(head+P(33,4.5),2.3,2.6,n=14),INK)
    s.detail('face','mouth','small profile mouth above the chin', (head+P(34,29),head+P(44,29)), '#723f39', 1.9)
    s.plate('hair','dark curls tuck under cap and form a low knot',
            ellipse(head+P(-29,5),23,37,.34,n=26),41,INK)
    s.plate('knot','gathered hair at nape',ellipse(head+P(-51,26),18,17,n=22),34,INK)
    s.plate('ear','ear sits where jaw meets hairline', ellipse(head+P(-11,12),9,11,-.35,n=20),42,SKIN)
    s.detail('ear','ear-line','inside turn of the ear', bezier(head+P(-17,9),head+P(-10,3),head+P(-6,9),head+P(-8,16)),SHADE,2)
    cap = head+P(0,-25)
    s.plate('cap','curved work cap crown hugs the swept hair',
            bezier(cap+P(-45,20),cap+P(-43,-26),cap+P(20,-41),cap+P(37,-4))+
            (cap+P(42,10),cap+P(-7,17)),43,MOSS)
    s.detail('cap','cap-front','cap crown splits into a light front and dark side',
             bezier(cap+P(1,19),cap+P(-15,0),cap+P(-9,-23),cap+P(16,-29))+
             (cap+P(53,-10),cap+P(50,25)),SAGE)
    s.plate('visor','short brim projects in the direction of the gaze',
            bezier(cap+P(-1,15),cap+P(22,1),cap+P(58,5),cap+P(75,20))+
            bezier(cap+P(75,20),cap+P(70,26),cap+P(42,25),cap+P(24,18))[1:],45,MOSS)

    # Both arms are solved from their task, one to the knee and one to the can.
    def arm(name, shoulder, wrist, lengths, branch, z, sleeve, skin, glove):
        support = SupportFrame(name+'-arm-plane',name,(0,0,z))
        params = LimbParameters(shoulder,*lengths,wrist,branch,20,14,14,9,support)
        limb = construct_limb(params)
        s.plate(name+'-upper','work-shirt sleeve stops before the elbow',limb.upper_arm.outline,z,sleeve)
        s.plate(name+'-fore','exposed forearm runs from solved elbow to wrist',limb.forearm.outline,z+.2,skin)
        t = norm(limb.elbow-shoulder)
        q = mix(shoulder, limb.elbow,.78)
        s.detail(name+'-upper',name+'-sleeve-hem','warm sleeve hem across the upper arm',
                 band(q-t.scale(3),q+t.scale(3),17,17),'#c98c4d')
        tangent = limb.palm.tangent
        palm = wrist+tangent.scale(8)
        s.plate(name+'-hand','palm continues from wrist toward the contact',
                ellipse(palm,16,10,math.atan2(tangent.v,tangent.u),n=24),z+2,glove)
        s.joints[name] = {'shoulder':xy(shoulder),'elbow':xy(limb.elbow),'wrist':xy(wrist),'palm':xy(palm)}
        return palm

    brace = near_knee+P(-28,-14)
    palm = arm('brace',P(326,314),brace,(67,58),-1,29,'#c99152',SHADE,SKIN)
    s.link('brace-hand','near-trouser',palm,'second hand rests on raised knee','brace-hand')
    # Place wrist behind the handle by the palm's reach, then resolve the arm.
    shoulder = P(313,316)
    wrist = grip+P(-9,4)
    palm = arm('pour',shoulder,wrist,(102,111),1,46,'#e8ba69',SKIN,SKIN)
    s.link('pour-hand','can-handle',grip,'palm closes around the top of the handle','pour-hand')
    s.detail('pour-hand','finger-wrap','knuckle line follows the curl of the grip',
             bezier(palm+P(0,4),palm+P(5,7),palm+P(9,7),palm+P(11,2)),SHADE,2)
    s.joints['legs']={'hip':xy(hip),'near_knee':xy(near_knee),'near_ankle':xy(near_ankle),
                      'far_knee':xy(far_knee),'far_ankle':xy(far_ankle)}
    s.link('near-trouser','near-boot',near_ankle+norm(near_knee-near_ankle).scale(3),'shared ankle socket','near-trouser')
    s.link('far-trouser','far-boot',far_ankle+norm(far_knee-far_ankle).scale(3),'shared ankle socket','far-trouser')


def vessel(s):
    # One angle turns body, handle and spout together; spray starts at that nozzle.
    angle = math.radians(18)
    u, v = P(math.cos(angle), math.sin(angle)),P(-math.sin(angle),math.cos(angle))
    o = P(514,385)
    def a(x,y): return o+u.scale(x)+v.scale(y)
    bail = bezier(a(-43,-20),a(-70,-116),a(40,-114),a(43,-23),30)
    tube = tuple(normal(norm(bail[min(i+1,30)]-bail[max(0,i-1)])).scale(6) for i in range(31))
    s.plate('can-handle','open bail returns to two sockets on the vessel',
            tuple(p+n for p,n in zip(bail,tube))+tuple(p-n for p,n in reversed(list(zip(bail,tube)))),
            33,DARK_BLUE)
    s.detail('can-handle','bail-light','faint highlight on the top of the curved bail',bail[5:25],LIGHT_BLUE,1.9)
    grip = bail[12]
    base, mouth = a(29,27), a(110,-17)
    spout = bezier(base,a(68,18),a(86,-13),mouth,22)
    widths = [17-11*i/22 for i in range(23)]
    offsets = [normal(norm(spout[min(i+1,22)]-spout[max(0,i-1)])).scale(r) for i,r in enumerate(widths)]
    s.plate('can-spout','tapered spout emerges at the lower wall and reaches outward',
            tuple(p+n for p,n in zip(spout,offsets))+tuple(p-n for p,n in reversed(list(zip(spout,offsets)))),34,DARK_BLUE)
    s.detail('can-spout','spout-glint','thin wash follows the spout bend',tuple(p-n.scale(.4) for p,n in zip(spout,offsets)),LIGHT_BLUE,3)
    s.plate('can-body','tipped elliptical watering vessel encloses the bottom of the spout',
            (a(-56,-28),a(53,-27),a(45,31)) +
            bezier(a(45,31),a(37,53),a(-35,56),a(-48,34))[1:], 38,BLUE)
    s.detail('can-body','can-volume','low light rounds the far side of the can',
             bezier(a(-15,-30),a(-31,4),a(-24,37),a(-5,54))+(a(-60,58),a(-64,-31)),DARK_BLUE)
    s.detail('can-body','can-stripe','painterly highlight follows the belly',
             bezier(a(20,-11),a(23,0),a(20,12),a(19,17)), LIGHT_BLUE,4)
    s.plate('can-rim','ellipse exposes the dark filling mouth of the tipped can',ellipse(a(-1,-29),55,14,angle,n=42),39,DARK_BLUE)
    s.detail('can-rim','rim-light','the rolled metal rim catches light',
             tuple(a(54*math.cos(t/24*math.pi),-29+12*math.sin(t/24*math.pi)) for t in range(25)),LIGHT_BLUE,3)
    s.plate('can-neck','rose fitting seats on the tapered spout', band(a(103,-16),a(119,-15),5,12),35,BLUE)
    nozzle = a(119,-15)
    s.plate('rose','oval sprinkler face gives the water multiple exits',ellipse(nozzle,4,13,angle+.30,n=24),36,LIGHT_BLUE)
    for i in (-1,0,1):
        p = nozzle+v.scale(i*6)
        s.detail('rose',f'rose-hole-{i+2}','dark perforation on the rose',ellipse(p,1.3,1.3,n=10),DARK_BLUE)
    s.link('can-neck','can-spout',mouth,'rose fitting overlaps the spout outlet','can-neck')
    return grip, nozzle, v


def plant(s):
    lip = P(753,551)
    local = lambda x,y: lip+P(x,y)
    s.plate('pot-wall','tapered ceramic vessel shares its lip and ground with the plant',
            (local(-61,0),local(61,0),local(46,45))+
            bezier(local(46,45),local(39,55),local(-39,57),local(-46,46))[1:],20,'#b65b46')
    s.detail('pot-wall','pot-light','warm face turns away from a cool right edge',
             (local(-59,-2),local(-5,-2),local(-7,56),local(-63,56)), '#d17b56')
    s.detail('pot-wall','pot-groove','throwing groove follows the foot of the pot',
             bezier(local(-43,41),local(-22,49),local(18,52),local(43,42)), '#894c43',2.7)
    s.plate('pot-lip','open elliptical lip cradles dark soil',ellipse(lip,62,17,n=40),23, '#d18a61')
    s.plate('soil','dark inset remains visible around the stem and water',ellipse(lip+P(0,-2),53,11,n=40),24,'#5d4941')
    root = local(15,-5)
    crown = local(72,-190)
    stem = bezier(root,local(17,-50),local(39,-144),crown,28)
    def tapered_wire(name, points, width, z, color, meaning):
        offsets = [normal(norm(points[min(i+1,len(points)-1)]-points[max(0,i-1)])).scale(width*(1-.68*i/(len(points)-1)))
                   for i in range(len(points))]
        s.plate(name,meaning,tuple(p+d for p,d in zip(points,offsets))+
                tuple(p-d for p,d in reversed(list(zip(points,offsets)))),z,color)
    tapered_wire('stem',stem,5,26,MOSS,'main live stem grows upward and leans toward the light')
    # Leaves all share a growth rule: stalk on the stem, curved axis, widest at mid-blade.
    for seq,(station, delta, width, curl, shade) in enumerate([
            (5,(57,-12),13,.25,MOSS), (10,(80,-36),21,.26,SAGE),
            (14,(-74,-65),22,-.14,MOSS), (17,(67,-40),19,.18,'#50906b'),
            (21,(-42,-70),17,-.18,SAGE), (25,(47,-58),17,.30,MOSS),
            (28,(-4,-46),11,.15,'#50906b')],1):
        anchor, axis = stem[station], P(*delta)
        tip = anchor+axis
        twig = anchor+axis.scale(.22)
        name = f'leaf-{seq}'
        tapered_wire(name+'-petiole',(anchor,twig+axis.scale(.06)),2.6,27,MOSS,'stalk grows from a station on the main stem')
        across = normal(norm(axis))
        center = bezier(twig, twig+axis.scale(.24)+across.scale(curl*width),
                        tip-axis.scale(.22)+across.scale(curl*width*2),tip,18)
        widths = [math.sin(i*math.pi/18)**1.18*width for i in range(1,18)]
        upper = [p+across.scale(r) for p,r in zip(center[1:-1],widths)]
        lower = [p-across.scale(r*.77) for p,r in zip(center[1:-1],widths)]
        s.plate(name,'pointed leaf grows from its own petiole',
                (twig,*upper,tip,*reversed(lower)),29+seq*.15,shade)
        s.detail(name,name+'-facet','one half of the blade rolls away from the light',
                 (twig,*center[1:-1],tip,*reversed(lower)), '#30694e' if shade!=SAGE else '#649252')
        s.detail(name,name+'-vein','fine vein follows the structural leaf axis', center[1:16], '#a0bc76',1.1)
    s.link('stem','soil',mix(stem[0],stem[1],.35),'plant grows out of the soil inside the lip','stem')
    wet = lip+P(-16,-3)
    s.detail('soil','wet-soil','shallow dark wet patch just under the tip of the falling water',
             ellipse(wet,23,5,n=24), '#3b4e49')
    return wet


def watering(s, nozzle, v, target):
    # Ballistic arcs are partitioned into unequal, tapered strokes so water reads
    # as a changing spray rather than strings tied between two objects.
    for i, (offset,spread) in enumerate(zip((-8,-4,0,4,8),(-19,-9,0,12,21))):
        start = nozzle+v.scale(offset)+P(2,0)
        land = target+P(spread,(i%2)*3)
        def trajectory(t):
            return P(start.u+(land.u-start.u)*t,
                     start.v+(land.v-start.v)*(.09*t+.91*t*t))
        # Distinct breaks and widths, not parallel solid wires.
        phase = i*.018
        intervals = ((.011,.28+i*.02),(.35+phase,.54+phase),(.61+phase,.71+phase),(.78+phase,.85+phase),(.92,.974))
        color = ('#4994b0','#397eaa','#589eb9','#3e89b1','#71adbc')[i]
        for j,(lo,hi) in enumerate(intervals):
            ps = [trajectory(lo+(hi-lo)*k/8) for k in range(9)]
            offsets = [normal(norm(ps[min(k+1,8)]-ps[max(0,k-1)])).scale((1.6 if j<2 else 1.25)*math.sin((k+.4)/8.8*math.pi)**.5) for k in range(9)]
            s.plate(f'water-{i+1}-{j+1}','water falls under a common gravity curve from rose to soil',
                    tuple(p+d for p,d in zip(ps,offsets))+tuple(p-d for p,d in reversed(list(zip(ps,offsets)))),37+i*.03,color)
    for i,(dx,dy) in enumerate(((-19,-7),(-11,-13),(3,-16),(13,-9),(20,-13))):
        start = target+P(dx*.46, -1)
        end = target+P(dx,dy)
        s.plate(f'splash-{i+1}','impact droplet flies up from the wetted soil',band(start,end,1.1,1.7),38,'#8abdc7')
    s.joints['water']={'nozzle':xy(nozzle),'soil_target':xy(target)}


def backdrop():
    # These scene-setting marks do not participate in any object contact or occlusion.
    result = ['<!-- Warm paper and floor line establish the editorial plate. -->',
              f'<rect id="paper" width="{W}" height="{H}" fill="{PAPER}"/>',
              '<circle id="sun" cx="567" cy="229" r="111" fill="#f3d994"/>',
              '<!-- Ground shadows register the two weights on the same floor. -->',
              '<ellipse id="figure-shadow" cx="308" cy="603" rx="122" ry="13" fill="#e7cba8"/>',
              '<ellipse id="pot-shadow" cx="757" cy="605" rx="78" ry="10" fill="#e7cba8"/>',
              '<path id="ground-rule" d="M 105,617 H 868" stroke="#d9b99a" stroke-width="1.5"/>']
    for i,x in enumerate((115,144,171,448,484,604,650,851)):
        y = (612,601,610,610,598,615,603,616)[i]
        result.append(f'<!-- Sparse ground fleck. --><path id="ground-fleck-{i}" d="M {x},{y} h {6+i%3*4}" stroke="#d8b997" stroke-width="2"/>')
    return result


def build(out):
    s = Scene()
    grip, nozzle, v = vessel(s)
    gardener(s, grip)
    target = plant(s)
    watering(s,nozzle,v,target)
    faces = []
    for part in s.parts:
        try:
            faces.extend(component_faces((part,)))
        except ValueError as exc:
            raise ValueError(f'{part.name}: {exc}') from exc
    fragments = {}
    for polygon, color, member in visible_fragments(faces):
        fragments.setdefault((member,color), []).append(polygon)
    for link in s.links:
        where = P(*link['at'])
        measured = {member for (member,_), shapes in fragments.items() if any(
            _inside(where,tuple(P(x,y) for x,y,z in poly)) or
            _on_boundary(where,tuple(P(x,y) for x,y,z in poly)) for poly in shapes)}
        if link['front_at_contact'] not in measured:
            raise ValueError(f"{link['intent']}: expected visible {link['front_at_contact']}, found {sorted(measured)}")
        other = link['from'] if link['to'] == link['front_at_contact'] else link['to']
        if other in measured:
            raise ValueError(f"{link['intent']}: rear component was not hidden: {other}")
    regions = [(d,color,member) for (member,color), polys in fragments.items()
               if (d := _compound_path(polys))]
    counts = Counter(name for _,_,name in regions)
    for member in ('pour-hand','brace-hand','near-boot','far-boot','can-body','can-handle','rose','soil','stem','water-3-1','splash-3'):
        if not counts[member]:
            raise ValueError(f'action witness is fully hidden: {member}')
    root = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
            '<title>Last water before dusk</title>',
            '<desc>A crouching gardener tilts a watering can over a potted plant.</desc>',
            *backdrop(), '<g stroke-linecap="round" stroke-linejoin="round">']
    for d, color, name in regions:
        root.append(f'<!-- {s.notes[name]} --><path id="{name}" fill="{color}" d="{d}"/>')
    root.append('<defs>')
    for d, _, name in regions:
        if name in s.ink:
            root.append(f'<clipPath id="clip-{name}"><path d="{d}"/></clipPath>')
    root.append('</defs>')
    for _,_,name in regions:
        if name in s.ink:
            root.append(f'<g clip-path="url(#clip-{name})">'+''.join(s.ink[name])+'</g>')
    root.extend(('</g>','</svg>',''))
    out.mkdir(parents=True,exist_ok=True)
    (out/'artwork.svg').write_text('\n'.join(root),encoding='utf-8',newline='\n')
    report = {'canvas':[W,H], 'faces':len(faces),'regions':len(regions),
              'joints':s.joints, 'attachments':s.links,
              'components':[{ 'id':c.name,'intent':c.intent,'vertices':len(c.outline),
                              'depth':c.support.origin[2],'visible':bool(counts[c.name])} for c in s.parts]}
    (out/'construction.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n',encoding='utf-8',newline='\n')


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('--out',type=Path,required=True,help='output directory for SVG and construction register')
    build(cli.parse_args().out)
