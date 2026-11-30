# SPDX-License-Identifier: AGPL-3.0-or-later
"""Construct a suspended enamel pail from a lathed shell and attached sweeps."""
from argparse import ArgumentParser
from collections import defaultdict
import importlib.util
import json
from math import cos, dist, hypot, pi, sin, sqrt
from pathlib import Path

spec = importlib.util.spec_from_file_location('vector_visibility', Path(__file__).with_name('vector_visibility.py'))
visibility = importlib.util.module_from_spec(spec)
spec.loader.exec_module(visibility)


def sub(a, b):
    return tuple(x-y for x, y in zip(a,b))


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def unit(a):
    length = sqrt(sum(x*x for x in a))
    return tuple(x/length for x in a)


def project(p):
    x,y,z = p
    c,s = cos(.145),sin(.145)
    h,v = cos(.76),sin(.76)
    u,w = c*x-s*y,s*x+c*y
    return (406+117*u, 350-117*(v*w+h*z), v*z-h*w)


class Mesh:
    def __init__(self):
        self.world = []
        self.screen = []

    def tri(self, name, paint, a,b,c):
        if a == b or a == c or b == c:
            return
        self.world.append(((a,b,c),paint,name))
        self.screen.append((tuple(map(project,(a,b,c))),paint,name))

    def join(self, name, paint, a,b):
        for j in range(len(a)):
            k = (j+1)%len(a)
            self.tri(name,paint,a[j],a[k],b[k])
            self.tri(name,paint,a[j],b[k],b[j])

    def tube(self, name, paint, knots, radius, sides=12):
        rings = []
        for j,p in enumerate(knots):
            tangent = unit(sub(knots[min(j+1,len(knots)-1)],knots[max(0,j-1)]))
            u = unit(cross(tangent,(0,0,1) if abs(tangent[2]) < .98 else (0,1,0)))
            v = cross(tangent,u)
            rings.append(tuple(tuple(p[k]+radius*(cos(t)*u[k]+sin(t)*v[k]) for k in range(3))
                               for t in angles(sides)))
        for a,b in zip(rings,rings[1:]):
            self.join(name,paint,a,b)
        for at in (0,-1):
            ring = rings[at]
            for j in range(len(ring)):
                self.tri(name,paint,knots[at],ring[j],ring[(j+1)%len(ring)])
        return rings


def angles(n):
    return (2*pi*j/n for j in range(n))


def band(m, profile, map_ring, n, names):
    rings = [tuple(map_ring(r,z,t) for t in angles(n)) for r,z in profile]
    for (name,paint),a,b in zip(names,rings[:-1],rings[1:],strict=True):
        m.join(name,paint,a,b)


Z_BOTTOM = -1.66
WALL_Y = 1.62
Z_CROWN = 1.73
BAIL_R = .042
PEG_R = .091
X_PIVOT,Z_PIVOT = 1.271,-.085
OPEN_R = 1.205


def smoothstep(x):
    x = max(0,min(1,x))
    return x*x*(3-2*x)


def make_pail(m):
    # One section: from under the foot, up the enamel, across the rolled
    # edge, down the inner wall and into the shallow dished bottom.
    profile = [(0,Z_BOTTOM),(.824,Z_BOTTOM),(.911,-1.623),(.948,-1.57),(.964,-1.523),
               (.972,-1.49),(1.167,-.175),(1.19,.011),(1.206,.05),(1.268,.066),
               (1.299,.105),(1.293,.158),(1.256,.184),(1.222,.18),(OPEN_R,.149),
               (1.158,-.14),(.916,-1.35),(.867,-1.412),(.72,-1.457),(0,-1.477)]
    names = [('foot','sole')]*3+[('foot','seam'),('foot','ochre')]+[('wall','enamel')]*2+[
        ('wall','shoulder'),('rim','rim-dark'),('rim','rim'),('rim','rim-lustre'),('rim','rim-glint'),
        ('rim','rim'),('rim','rim-dark'),('inside','lining'),('inside','lining'),
        ('inside','lining'),('inside-floor','basin'),('inside-floor','basin')]
    band(m, profile, lambda r,z,t:(r*cos(t),r*sin(t),z),72,names)
    for side,tag in [(-1,'left'),(1,'right')]:
        name = 'ear-'+tag
        # Sink the ear flange into the curved outer skin, not into the cavity.
        def at_ear(r,offset,t):
            y,z=r*cos(t),Z_PIVOT+r*sin(t)
            (r0,z0),(r1,z1)=next((a,b) for a,b in zip(profile[:9],profile[1:9]) if a[1]<=z<b[1])
            outer=r0+(r1-r0)*(z-z0)/(z1-z0)
            return side*(sqrt(outer**2-y*y)+offset),y,z
        band(m,[(0,-.008),(.119,-.008),(.133,.028),(.121,.064),(.092,.103),(.066,.215),(0,.215)],at_ear,24,
             [(name,'rim-dark'),(name,'rim-dark'),(name,'rim'),(name,'rim-lustre'),(name,'metal'),(name,'brass')])
    def bail_knot(t):
        height = sin(t)
        # Form a short outward crank at each end, below the main arch.
        flare = .19*smoothstep(height/.065)*(1-smoothstep((height-.17)/.21))
        return (X_PIVOT+flare)*cos(t),0,Z_PIVOT+(Z_CROWN-Z_PIVOT)*height
    knots = [bail_knot(pi*j/44) for j in range(45)]
    return knots,m.tube('bail','wire',knots,BAIL_R)


def make_mount(m, lift):
    z = Z_CROWN-BAIL_R-PEG_R+lift
    # Rounded mounting rose fixed to the wall and an exposed bracket tip.
    band(m,[(0,WALL_Y),(.304,WALL_Y),(.307,WALL_Y-.045),(.268,WALL_Y-.09),(.244,WALL_Y-.125),
            (.185,WALL_Y-.132),(0,WALL_Y-.132)],
         lambda r,y,t:(r*cos(t),y,z+1.20*r*sin(t)),36,
         [('rose','rim-dark'),('rose','rim-dark'),('rose','metal'),('rose','rim'),('rose','rim-lustre'),('rose','rim')])
    for dz in (-.19,.19):
        m.tube('screw','brass',[(0,WALL_Y-.12,z+dz),(0,WALL_Y-.148,z+dz)],.027,12)
    # Along y at the bearing; only the part beyond the bearing bends upward.
    knots = [(0,WALL_Y-.105,z),(0,.72,z),(0,.22,z),(0,0,z),(0,-.18,z),
             (0,-.235,z+.015),(0,-.275,z+.051),(0,-.293,z+.10),(0,-.295,z+.167)]
    rings = m.tube('peg','shaft',knots,PEG_R)
    m.tube('finial','brass',[(0,-.295,z+.145),(0,-.295,z+.197),(0,-.295,z+.213)],.096)
    return z,knots,rings


def clip_axis(poly, axis, bound, side):
    clipped = []
    for a,b in zip(poly,poly[1:]+poly[:1]):
        da,db = side*(a[axis]-bound),side*(b[axis]-bound)
        if da >= 0:
            clipped.append(a)
        if (da < 0 < db) or (db < 0 < da):
            t = da/(da-db)
            clipped.append(tuple(x+t*(y-x) for x,y in zip(a,b)))
    return tuple(clipped)


def bearing_clearance(mesh, rings, z):
    # The upper facets of the straight shaft's cross-section at y=0.
    # Each plane is a supporting plane for the middle peg strips. Outside
    # those strips the peg is separated from the bail in y, including the nose.
    envelope = sorted({(round(p[0],12),p[2]) for p in rings[3] if p[2] >= z-1e-12})
    envelope = sorted({x:max(v for u,v in envelope if u == x) for x,_ in envelope}.items())
    wire = [tri for tri,_,n in mesh.world if n == 'bail']
    wire_y = [p[1] for tri in wire for p in tri]
    if not (max(p[1] for ring in rings[4:] for p in ring) < min(wire_y)
            and min(p[1] for ring in rings[:3] for p in ring) > max(wire_y)):
        raise ValueError('peg ends no longer separated from bail in y')
    clearance = []
    for (a,za),(b,zb) in zip(envelope,envelope[1:]):
        def height(x):
            return za+(x-a)*(zb-za)/(b-a)
        if any(p[2] > height(p[0])+1e-10 for ring in rings[2:5] for p in ring):
            raise ValueError('middle peg leaves straight-shaft envelope')
        for tri in wire:
            if max(p[0] for p in tri) < a or min(p[0] for p in tri) > b:
                continue
            for x,_,wz in clip_axis(clip_axis(tri,0,a,1),0,b,-1):
                clearance.append(wz-height(x))
    return min(clearance)


def axis_section(mesh, part, y, z, side):
    """Intersections of a fixed y/z line with the actual closed mesh."""
    hits = set()
    for (a,b,c),_,name in mesh.world:
        if name != part:
            continue
        ab,ac = sub(b,a),sub(c,a)
        d = cross(ab,ac)[0]
        if abs(d) < 1e-12:
            continue
        dy,dz = y-a[1],z-a[2]
        u = (dy*ac[2]-dz*ac[1])/d
        v = (ab[1]*dz-ab[2]*dy)/d
        if min(u,v,1-u-v) >= -1e-9:
            x = side*(a[0]+u*ab[0]+v*ac[0])
            if x > 0:
                hits.add(round(x,12))
    return sorted(hits)


def pivot_witness(mesh, end, part, side):
    x,y,z = end
    ear = axis_section(mesh, part, y, z, side)
    # At the pivot height only the inner lining and outer wall border the shell.
    shell = sorted(axis_section(mesh,'inside',y,z,side)+axis_section(mesh,'wall',y,z,side))
    if len(ear) != 2 or len(shell) != 2:
        raise ValueError(f'unexpected pivot section at {part}: {ear}, {shell}')
    bail = axis_section(mesh,'bail',y,z,side)
    if len(bail) != 2:
        raise ValueError(f'unexpected bail section at {part}: {bail}')
    tip_in_ear = min(side*x-ear[0],ear[1]-side*x)
    bail_in_ear = min(bail[1],ear[1])-max(bail[0],ear[0])
    ear_in_shell = min(shell[1],ear[1])-max(shell[0],ear[0])
    return {'part':part, 'end_xyz': [round(p,8) for p in end],
            'ear_section_abs_x': [round(p,8) for p in ear],
            'shell_section_abs_x': [round(p,8) for p in shell],
            'bail_section_abs_x': [round(p,8) for p in bail],
            'endpoint_inset':round(tip_in_ear,8), 'bail_ear_overlap':round(bail_in_ear,8),
            'flange_overlap':round(ear_in_shell,8)}


def contains(poly, x, y, tol=1e-7):
    edges = [(b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0])
             for a,b in zip(poly,poly[1:]+poly[:1])]
    return (max(edges)>tol and min(edges)>=-tol) or (min(edges)<-tol and max(edges)<=tol)


def probe(mesh, fragments, wanted, target, hidden=None):
    """An independent screen-plane sample from triangle intersections, then check emitted fragments."""
    normals = []
    for tri,_,name in mesh.screen:
        n = cross(sub(tri[1],tri[0]),sub(tri[2],tri[0]))
        if abs(n[2]) > 1e-7:
            normals.append((tri,name,n))
    px,py,_ = project(target)
    for dx,dy in sorted(((i,j) for i in range(-21,22,3) for j in range(-21,22,3)),key=lambda p:hypot(*p)):
        x,y = px+dx+.371,py+dy+.673
        hits = sorted(((a[0][2]-(n[0]*(x-a[0][0])+n[1]*(y-a[0][1]))/n[2],name)
                       for a,name,n in normals if contains(a,x,y)),reverse=True)
        if not hits or hits[0][1] != wanted or (hidden and not any(n == hidden for _,n in hits[1:])):
            continue
        actual = sorted({name for poly,_,name in fragments if contains(poly,x,y)})
        if actual != [wanted]:
            raise ValueError(f'bad solver witness at {(x,y)}: expected {wanted}; got {actual}')
        return {'screen_xy':[round(x,5),round(y,5)],'intersections':[[round(d,7),n] for d,n in hits],
                'visible_fragment':actual[0]}
    raise ValueError(f'no ray for {wanted} hiding {hidden}')


# Screen-space light on each solid material, separate from depth classification.
PAINTS = {
    'sole': ['#97532e','#492931'], 'seam':['#a95a32','#61382e'],
    'ochre':['#efa950','#bd7337','#83412e'],
    'enamel':['#f8cc78','#f4bc60','#dc8d44','#9f4f38'],
    'shoulder':['#ffe29c','#facb7b','#b6603c'],
    'rim-dark':['#123740','#102a34'],
    'rim':['#669a92','#396b69','#173c48'],
    'rim-lustre':['#83a99c','#4f8180','#28505b'],
    'rim-glint':['#b4c8ad','#75978b','#416366'],
    'lining':['#805b42','#ca9d6c','#f8dcb0','#eacc94'],
    'basin':['#a4774f','#dcc08c','#eed3a2'],
    'metal':['#7da29b','#3e686c','#254953'],
    'shaft':['#264752','#8ead9f','#4c7674','#264752'],
    'wire':['#e3cf9d','#aeaa8b','#797e6b','#545f56'],
    'brass':['#ffe4a5','#c99c54','#806943'],
}


def path_for(tris):
    commands=[]
    for tri in tris:
        signed = sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(tri,tri[1:]+tri[:1]))
        if abs(signed)<1e-9:
            continue
        if signed<0:
            tri=list(reversed(tri))
        commands.append('M '+' L '.join(f'{x:.9f} {y:.9f}' for x,y,_ in tri)+' Z')
    return ' '.join(commands)


def render(m,fragments):
    groups=defaultdict(list)
    for poly,paint,name in fragments:
        groups[name,paint].append(poly)
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 640">',
         '<title>雨停以后 · After the rain</title>',
         '<desc>An ochre enamel pail hangs by a wire bail from a peg on a blue-green wall.</desc>',
         '<defs><radialGradient id="air" gradientUnits="userSpaceOnUse" cx="251" cy="182" r="621">'
         '<stop stop-color="#567a7c"/><stop offset=".56" stop-color="#365960"/><stop offset="1" stop-color="#223d49"/></radialGradient>',
         '<linearGradient id="licht" x2=".82" y2="1"><stop stop-color="#d5cba2" stop-opacity=".18"/><stop offset="1" stop-color="#84a4a3" stop-opacity="0"/></linearGradient>',
         '<filter id="penumbra" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="11"/></filter>',
         '<filter id="wash" x="-15%" y="-15%" width="130%" height="130%"><feGaussianBlur stdDeviation="11"/></filter><filter id="near-wall" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4"/></filter>']
    for paint,colors in PAINTS.items():
        bounds = {'wire':(256,200,559,225),'metal':(303,100,480,252),'brass':(315,100,466,284),
                  'enamel':(242,378,568,493),'lining':(345,231,455,422),'shaft':(370,144,401,132)}
        x,y,x2,y2 = bounds.get(paint, (275,330,570,389))
        stops=''.join(f'<stop offset="{i/(len(colors)-1):.4f}" stop-color="{c}"/>' for i,c in enumerate(colors))
        svg.append(f'<linearGradient id="{paint}" gradientUnits="userSpaceOnUse" x1="{x}" y1="{y}" x2="{x2}" y2="{y2}">{stops}</linearGradient>')
    svg.append('</defs><rect width="800" height="640" fill="url(#air)"/>')
    # Soft fall of window light on the wall only; it cannot act as a floor.
    svg.append('<path d="M-60 -55H307L769 700H567L-60 155Z" fill="url(#licht)" filter="url(#wash)"/>')
    for names,blur,lx,lz,opacity in [(('rose','screw'),'near-wall',.60,-.85,.52),(None,'penumbra',.66,-.78,.46)]:
        def cast(p):
            d = WALL_Y-p[1]
            return project((p[0]+lx*d,WALL_Y,p[2]+lz*d))
        d=path_for([tuple(map(cast,tri)) for tri,_,name in m.world
                    if (name in names if names else name not in ('rose','screw'))])
        svg.append(f'<path d="{d}" fill="#152731" opacity="{opacity}" filter="url(#{blur})"/>')
    # Underpaint the opaque silhouette to avoid backdrop-colored raster seams
    # at adjoining color bands; this supplies no art-directed visibility mask.
    svg.append(f'<path d="{path_for([tri for tri,_,_ in m.screen])}" fill="#585443"/>')
    svg.extend(f'<path data-part="{name}" d="{d}" fill="url(#{paint})"/>'
               for (name,paint),polys in groups.items() if (d:=path_for(polys)))
    svg.append('</svg>')
    return '\n'.join(svg)+'\n'


def composition(lift=0):
    m=Mesh()
    bail,bail_rings=make_pail(m)
    z,_,peg_rings=make_mount(m,lift)
    fragments=list(visibility.visible_fragments(m.screen))
    wire_pt=min(bail_rings[len(bail)//2],key=lambda p:p[2])
    peg_pt=max(peg_rings[3],key=lambda p:p[2])
    gap=wire_pt[2]-peg_pt[2]
    pivots = [pivot_witness(m,bail[0],'ear-right',1), pivot_witness(m,bail[-1],'ear-left',-1)]
    # Both legs must clear the entire rolled lip, including between vertices.
    rim = [p for tri,_,n in m.world if n == 'rim' for p in tri]
    rim_z0,rim_z1 = min(p[2] for p in rim),max(p[2] for p in rim)
    max_rim_x = max(abs(p[0]) for p in rim)
    rim_clearance = min(
        max(min(p[0] for p in clip),-max(p[0] for p in clip))-max_rim_x
        for tri,_,n in m.world if n == 'bail'
        if (clip:=clip_axis(clip_axis(tri,2,rim_z0,1),2,rim_z1,-1)))
    clearance = bearing_clearance(m,peg_rings,z)
    wire = [p for tri,_,n in m.world if n == 'bail' for p in tri]
    wire_y0,wire_y1 = min(p[1] for p in wire),max(p[1] for p in wire)
    above_wire = [min(p[2] for p in tri) for tri,_,n in m.world if n in ('rose','screw','peg','finial')
                  and min(p[1] for p in tri)<=wire_y1 and max(p[1] for p in tri)>=wire_y0]
    vertical_separation = min(above_wire)-max(p[2] for p in wire)
    # The first bend ring is tilted, so its vertices reach behind its center.
    upturn_y1 = max(max(p[1] for ring in peg_rings[4:] for p in ring),
                   max(p[1] for tri,_,n in m.world if n == 'finial' for p in tri))
    nose_gap = wire_y0 - upturn_y1
    wall_clear=WALL_Y-max(p[1] for tri,_,n in m.world if n not in ('rose','screw','peg','finial') for p in tri)
    supported=(abs(gap)<1e-9 and dist(wire_pt,peg_pt)<1e-9 and clearance>-1e-9
               and all(min(w['endpoint_inset'],w['bail_ear_overlap'],w['flange_overlap'])>0 for w in pivots)
               and wall_clear>0 and nose_gap>0 and rim_clearance>0)
    cavity=probe(m,fragments,'inside-floor',(.23,.70,-1.46))
    occlusion=probe(m,fragments,'wall',(0,-1,-1.0),hidden='inside')
    r=lambda x:round(x,8)
    return render(m,fragments), {
        'canvas':[800,640], 'projected_triangles': len(m.screen), 'visible_fragments':len(fragments),
        'frame':'orthographic; depth increases toward eye; no ground object',
        'supports':{'pass':supported, 'wire_bottom_minus_peg_top':r(gap), 'wire_bearing_point':list(map(r,wire_pt)),
                    'peg_bearing_point':list(map(r,peg_pt)), 'minimum_facet_clearance_above_peg':r(clearance),
                    'pivot_axis_sections':pivots, 'bail_to_rolled_rim_x_clearance_lower_bound':r(rim_clearance), 'nearest_pail_vertex_from_wall':r(wall_clear),
                    'wire_to_upturn_y_clearance_lower_bound':r(nose_gap),
                    'mount_above_entire_wire_lower_bound':r(vertical_separation), 'mount_lift':lift},
        'cavity':{'mouth_radius':OPEN_R,'z_of_inner_bottom':-1.477,'z_of_outer_bottom':Z_BOTTOM,
                  'ray':cavity},'overlap_ray':occlusion}


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--out-dir',type=Path,required=True)
    parser.add_argument('--lift-mount',action='store_true',help='render registered broken-support control')
    args=parser.parse_args()
    svg,record=composition(.31 if args.lift_mount else 0)
    if record['supports']['pass'] == args.lift_mount:
        raise SystemExit('unexpected result of support check')
    if args.lift_mount and record['supports']['mount_above_entire_wire_lower_bound'] <= 0:
        raise SystemExit('lift control did not establish positive air gap')
    args.out_dir.mkdir(parents=True,exist_ok=True)
    (args.out_dir/'artwork.svg').write_bytes(svg.encode())
    (args.out_dir/'construction.json').write_bytes((json.dumps(record,indent=2,sort_keys=True)+'\n').encode())
    print(f"{len(svg)} SVG bytes; support check: {'PASS' if record['supports']['pass'] else 'REJECT'}")


if __name__ == '__main__':
    main()
