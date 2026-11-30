# SPDX-License-Identifier: AGPL-3.0-or-later
"""Build a still life from attached parts; the reference is not a build input."""
from argparse import ArgumentParser
from dataclasses import dataclass
import importlib.util
import json
from math import cos, sin, pi, sqrt
from pathlib import Path

# -I removes the script directory from sys.path. Load only this exact sibling.
_solver = importlib.util.spec_from_file_location('vector_visibility', Path(__file__).with_name('vector_visibility.py'))
_visibility = importlib.util.module_from_spec(_solver)
_solver.loader.exec_module(_visibility)


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def unit(a):
    length = sqrt(dot(a, a))
    return tuple(x/length for x in a)


@dataclass(frozen=True)
class Camera:
    center: tuple
    scale: float
    azimuth: float
    elevation: float
    roll: float
    distance: float

    def project(self, point):
        c, s = cos(self.azimuth), sin(self.azimuth)
        h, v = cos(self.elevation), sin(self.elevation)
        x, y, z = point
        across, away = c*x-s*y, s*x+c*y
        x, y = across, -(v*away+h*z)
        depth = -h*away+v*z
        r, t = cos(self.roll), sin(self.roll)
        zoom = self.scale/(1-depth/self.distance)
        # Reciprocal camera distance is affine on projected planes.
        return self.center[0]+zoom*(r*x-t*y), self.center[1]+zoom*(t*x+r*y), zoom


class Mesh:
    def __init__(self, camera):
        self.camera = camera
        self.faces = []
        self.world = []
        self.intents = {}

    def tri(self, name, intent, fill, a, b, c):
        self.intents.setdefault(name, intent)
        self.world.append((a,b,c))
        self.faces.append((tuple(map(self.camera.project, (a,b,c))), fill, name))

    def quad(self, name, intent, fill, a, b, c, d):
        self.tri(name, intent, fill, a, b, c)
        self.tri(name, intent, fill, a, c, d)

    def sweep(self, name, intent, centerline, radius, fill, edge=None, sides=8):
        """A circular solid section travels along its attached 3-D centerline."""
        rings = []
        for i, p in enumerate(centerline):
            tangent = unit(sub(centerline[min(i+1,len(centerline)-1)], centerline[max(i-1,0)]))
            axis = (0,0,1) if abs(tangent[2]) < 0.93 else (0,1,0)
            u = unit(cross(tangent, axis))
            v = cross(tangent, u)
            r = radius(i) if callable(radius) else radius
            rings.append([tuple(p[k]+r*(cos(t)*u[k]+sin(t)*v[k]) for k in range(3))
                          for t in (2*pi*j/sides for j in range(sides))])
        for left, right in zip(rings, rings[1:]):
            for j in range(sides):
                k = (j+1)%sides
                self.quad(name,intent,edge if edge and sides//2 < j < sides-1 else fill,
                          left[j],left[k],right[k],right[j])
        for ring in (rings[0],rings[-1]):
            for j in range(1,sides-1):
                self.tri(name,intent,fill,ring[0],ring[j],ring[j+1])

    def rim(self, name, place, u0, v0, rx, ry, band, thickness, paint, facets=40, power=.82):
        """A bevelled annulus, with no glass fill: paper remains visible inside."""
        rings = []
        for inset, w in ((0,0),(.24,thickness),(1,thickness),(1,0),(.17,-thickness*.65)):
            ring = []
            for i in range(facets):
                t = 2*pi*i/facets
                c, s = cos(t), sin(t)
                ring.append(place(u0+(rx-band*inset)*abs(c)**power*(1 if c>=0 else -1),
                                  v0+(ry-band*inset)*abs(s)**power*(1 if s>=0 else -1),w))
            rings.append(ring)
        for layer,(a,b) in enumerate(zip(rings,rings[1:]+rings[:1])):
            for i in range(facets):
                j = (i+1)%facets
                fill=paint[layer]
                if layer==1 and facets*.16<i<facets*.44:
                    fill=paint[-1]
                self.quad(name,'Bevelled rim surrounds an unfilled aperture',fill,a[i],a[j],b[j],b[i])


def curve(a,b,c,d,n=10):
    return [tuple((1-t)**3*a[k]+3*t*(1-t)**2*b[k]+3*t*t*(1-t)*c[k]+t**3*d[k]
                  for k in range(3)) for t in (i/n for i in range(n+1))]


@dataclass(frozen=True)
class Book:
    left: float
    right: float
    length: float
    gutter: float
    rises: tuple
    thickness: float
    cover: str
    edges: tuple
    papers: tuple

    def splay(self, y, span):
        # Outer paper edges lean together with the splay of the opened cover;
        # the central binding remains fixed. This is a stylized book volume.
        return 1 - (.43 * 2*y/self.length)/span

    def height(self,x,y):
        span=-self.left if x<0 else self.right
        return self.page_height(x/self.splay(y,span))

    def page_height(self,x):
        w,rise = (self.left,self.rises[0]) if x<0 else (self.right,self.rises[1])
        q = min(1,abs(x)/w)
        return self.gutter+rise*(1-(1-q)**3)

    def point(self,x,y,lift=0):
        span=-self.left if x<0 else self.right
        return (x*self.splay(y,span),y,self.page_height(x)+lift)

    def contains(self,x,y):
        return (-self.left*self.splay(y,-self.left)<=x<=self.right*self.splay(y,self.right)
                and abs(y)<=self.length/2)

    def contour(self, xs):
        y=self.length/2
        return [self.point(x,-y) for x in xs]+[self.point(x,y) for x in reversed(xs)]

    def draw(self,m):
        boundaries={}
        for side, span, paint, edge in (('left',-self.left,self.papers[0],self.edges[0]),
                                         ('right',self.right,self.papers[1],self.edges[1])):
            xs=sorted(span*i/10 for i in range(11))
            ymin,ymax=-self.length/2,self.length/2
            boundaries[side]=self.contour(xs)
            for a,b in zip(xs,xs[1:]):
                m.quad(side+'-page','Sheet rises from the common bound gutter',paint,
                       self.point(a,ymin),self.point(b,ymin),self.point(b,ymax),self.point(a,ymax))
                for end in (ymin,ymax):
                    m.quad(side+'-fore-edge','Exposed paper block below the sheet',edge,
                           self.point(a,end),self.point(b,end),self.point(b,end,-self.thickness),self.point(a,end,-self.thickness))
            m.quad(side+'-outer-edge','Exterior paper block below the sheet',edge,
                   self.point(span,ymin),self.point(span,ymax),self.point(span,ymax,-self.thickness),self.point(span,ymin,-self.thickness))
        margin=.13
        ymin,ymax=-self.length/2-margin,self.length/2+margin
        base=lambda x,y: self.point(x,y,-self.thickness-.07)
        xs=[-self.left-margin]+[-self.left+self.left*i/10 for i in range(11)]+[self.right*i/10 for i in range(1,11)]+[self.right+margin]
        for a,b in zip(xs,xs[1:]):
            m.quad('cover','Cover extends slightly beyond the page block',self.cover,base(a,ymin),base(b,ymin),base(b,ymax),base(a,ymax))
            m.quad('cover-lip','Exposed board thickness at the foot of the book','#254b55',
                   base(a,ymin),base(b,ymin),self.point(b,ymin,-self.thickness-.16),self.point(a,ymin,-self.thickness-.16))
        return boundaries


def path_data(cam,points,closed=True):
    xy=[cam.project(p)[:2] for p in points]
    return 'M '+' L '.join(f'{x:.2f} {y:.2f}' for x,y in xy)+(' Z' if closed else '')


def visible_paths(m):
    return [(name, f'<path data-part="{name}" fill="{color}" d="{data}"/>')
            for data,color,name in _visibility.visible_regions(m.faces)]


def shadow_on_page(m, book, object_faces, right, away):
    """Silhouette of the same solid projected along a fixed light ray onto bent paper."""
    def cast(p):
        x,y,z=p
        h=max(0,z-book.height(x,y))
        for _ in range(6):
            h=max(0,z-book.height(x+right*h,y+away*h))
        return x+right*h,y+away*h,z-h
    paths=[]
    for tri in object_faces:
        poly=[m.camera.project(cast(p)) for p in tri]
        area=sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(poly,poly[1:]+poly[:1]))
        if abs(area)>.002:
            if area<0:
                poly.reverse()
            paths.append('M '+' L '.join(f'{x:.3f} {y:.3f}' for x,y,d in poly)+' Z')
    return ' '.join(paths)


def bundle(out):
    svg, record = composition()
    out.mkdir(parents=True,exist_ok=True)
    (out/'artwork.svg').write_bytes(svg.encode('utf-8'))
    (out/'construction.json').write_bytes((json.dumps(record,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--out-dir',required=True,type=Path)
    bundle(parser.parse_args().out_dir)


def glasses(m, book):
    """Rounded front rims, fixed bridge and temples folded beneath the front."""
    x0,y0=.23,-.94
    angle,tilt=-.61,.24
    ux,uy=cos(angle),sin(angle)
    qx,qy=-uy,ux
    lift=bank=0
    def place(u,v,w=0):
        q=v*cos(tilt)-w*sin(tilt)
        return x0+u*ux+q*qx,y0+u*uy+q*qy,lift+bank*u+v*sin(tilt)+w*cos(tilt)
    d,rx,ry,band,bevel,power=1.20,.96,.87,.114,.044,.72
    paint=('#452726','#6d4136','#926350','#402925','#593631','#af7958')
    origin=len(m.world)
    for s,side in ((-1,'left'),(1,'right')):
        m.rim(side+'-rim',place,s*d,0,rx,ry,band,bevel,paint,facets=40,power=power)
    at=-d+rx-band*.33
    bridge=curve(place(at,.19),place(at+.075,.44,.02),place(-at-.075,.44,.02),place(-at,.19),8)
    m.sweep('bridge','Arched bridge joins the facing inner walls of both rims',bridge,band*.45,paint[1],paint[-1])
    clearance=lambda p:p[2]-book.height(*p[:2])
    across=lambda p:(p[0]-x0)*ux+(p[1]-y0)*uy
    def support(bank, side):
        return min((clearance(p)+bank*across(p),p) for tri,(_,_,name) in zip(m.world[origin:],m.faces[origin:])
                   if name==side+'-rim' for p in tri)
    # Tilt the front frame across its width until the two lowest rim points share a support height.
    lo,hi=-.5,.5
    for _ in range(28):
        mid=(lo+hi)/2
        if support(mid,'left')[0]>support(mid,'right')[0]:
            lo=mid
        else:
            hi=mid
    bank=(lo+hi)/2
    rests={side:support(bank,side) for side in ('left','right')}
    lift=.006-min(height for height,_ in rests.values())
    for i in range(origin,len(m.world)):
        tri=tuple((x,y,z+lift+bank*across((x,y,z))) for x,y,z in m.world[i])
        m.world[i]=tri
        _,fill,name=m.faces[i]
        m.faces[i]=(tuple(map(m.camera.project,tri)),fill,name)
    rec={'span_between_lens_centers':2*d,'rim_aperture_radii':[rx-band,ry-band],
         'front_supports':{side:{'xy':[round(v,5) for v in point[:2]],'mesh_vertex_clearance':round(height+lift,5)}
                           for side,(height,point) in rests.items()},'temples':{}}
    if not all(book.contains(*p[:2]) for _,p in rests.values()):
        raise ValueError('front support lies outside book')
    for s,side,reach,back in ((-1,'left',3.05,-.10),(1,'right',3.14,-.22)):
        hinge_v=.30*ry
        anchor, hinge = place(s*(d+.88*rx),hinge_v),place(s*(d+rx+.09),hinge_v-.02)
        m.sweep(side+'-hinge','Short endpiece connects rim to folding temple',[anchor,hinge],band*.39,paint[1])
        controls=[]
        for du,dq,h in ((.30,.51,.32),(-reach*.86,back+.30,.29),(-reach,back,.039)):
            x,y=hinge[0]+s*du*ux+dq*qx,hinge[1]+s*du*uy+dq*qy
            controls.append((x,y,book.height(x,y)+h))
        arm=curve(hinge,*controls,12)
        start=len(m.world)
        m.sweep(side+'-temple','Folded handle grows from hinge, runs behind the lenses and tapers onto the paper',
                arm,lambda i:band*(.46-.17*i/12),paint[0],paint[4],sides=8)
        if not book.contains(*arm[-1][:2]):
            raise ValueError(f'{side} temple tip lies outside book')
        gap=min(clearance(p) for tri in m.world[start:] for p in tri)
        if gap<0:
            raise ValueError(f'{side} temple penetrates analytic paper at a mesh vertex ({gap:.4f})')
        rec['temples'][side]={'hinge':[round(v,4) for v in hinge],'tip':[round(v,4) for v in arm[-1]],
            'tip_center_above_paper':.039,'min_vertex_clearance':round(gap,4)}
    apertures=[]
    for s in (-1,1):
        pts=[]
        for i in range(40):
            c,t=cos(i*pi/20),sin(i*pi/20)
            pts.append(place(s*d+(rx-band)*abs(c)**power*(1 if c>=0 else -1),
                             (ry-band)*abs(t)**power*(1 if t>=0 else -1),bevel))
        apertures.append(pts)
    return rec,apertures


def composition():
    cam=Camera((396,323),69,-.225,.69,-.17,21)
    book=Book(4.04,4.10,6.58,.43,(1.18,1.13),.31,'#487782',
              ('#c5987d','#d8ae8b'),('url(#paper-left)','url(#paper-right)'))
    m=Mesh(cam)
    boundaries=book.draw(m)
    marks=[]
    def stroke(name, points, tone, width):
        marks.append(f'<path data-part="{name}" d="{path_data(cam,points,False)}" fill="none" stroke="{tone}" stroke-width="{width}" stroke-linecap="round"/>')
    for side,(x0,x1) in (('left',(-3.79,-.035)),('right',(.04,3.87))):
        for j in range(13):
            y=-2.56+j*.412
            stroke(side+'-rules',[book.point(x0+(x1-x0)*i/40,y,.008) for i in range(41)],'#c9aa81',.66)
    # Short rows of pen marks, broken by pen lifts rather than fake type.
    for row,lengths in enumerate(((.29,.39,.40),(.24,.34,.35,.25),(.28,.37))):
        x=-3.10+.05*row
        y=1.89-.36*row
        for j,length in enumerate(lengths):
            mid=x+length*.50
            points=[book.point(x,y,.018),book.point(mid,y+(.032 if j%2==0 else -.02),.018),book.point(x+length,y-.004,.018)]
            stroke('notes',points,'#8b9d8b',1.5)
            x+=length+.083
    stroke('left-margin',[book.point(-3.46,-2.64,.012),book.point(-3.46,2.55,.012)],'#d39980',.85)
    # The ribbon emerges below the bound foot and bends toward the desk.
    y=-book.length/2
    ribbon=curve((-.10,y-.07,book.gutter-.29),(.07,y-.13,.10),(-.30,y-.85,.16),(-.22,y-1.03,.025),10)
    for a,b in zip(ribbon,ribbon[1:]):
        def shifted(p,dx): return p[0]+dx,p[1],p[2]
        for lo,hi,col in ((-.13,-.045,'#a94e38'),(-.045,-.019,'#d27f54'),(-.019,.13,'#b85b43')):
            m.quad('bookmark','Warm ribbon descends from the book binding',col,shifted(a,lo),shifted(a,hi),shifted(b,hi),shifted(b,lo))
    first_optic=len(m.world)
    optical,apertures=glasses(m,book)
    optical_parts={name for _,_,name in m.faces[first_optic:]}
    paths=visible_paths(m)
    shadow=shadow_on_page(m,book,m.world[first_optic:],.16,-.32)
    outline=' '.join(path_data(cam,p) for p in boundaries.values())
    paper_defs=[]
    for side,span in (('left',-book.left),('right',book.right)):
        x1,y1,_=cam.project(book.point(span,0))
        x2,y2,_=cam.project(book.point(0,0))
        paper_defs.append(f'<linearGradient id="paper-{side}" gradientUnits="userSpaceOnUse" x1="{x1:.2f}" x2="{x2:.2f}" y1="{y1:.2f}" y2="{y2:.2f}"><stop stop-color="#fff0d2"/><stop offset=".68" stop-color="#f8e5bf"/><stop offset="1" stop-color="#dfb88d"/></linearGradient>')
    for i,p in enumerate(apertures):
        paper_defs.append(f'<clipPath id="aperture-{i}"><path d="{path_data(cam,p)}"/></clipPath>')
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600">',
         '<title>借光 · An open notebook</title>',
         '<desc>Brown spectacles rest across the gutter of a ruled notebook, above a burnt-orange ribbon.</desc>',
         '<defs><linearGradient id="desk" x2=".82" y2="1"><stop stop-color="#477b7e"/><stop offset="1" stop-color="#2b5963"/></linearGradient>',
         '<filter id="ambient"><feGaussianBlur stdDeviation="14"/></filter><filter id="penumbra"><feGaussianBlur stdDeviation="4"/></filter>',
         *paper_defs, f'<clipPath id="paper-receiver"><path d="{outline}"/></clipPath></defs>',
         '<rect id="desk-surface" width="800" height="600" fill="url(#desk)"/>',
         f'<g id="desk-shadow" opacity=".48" filter="url(#ambient)"><path d="{outline}" fill="#153d48" transform="translate(3 30)"/></g>',
         '<g id="book-and-marks">',*(p for n,p in paths if n not in optical_parts),'</g>',
          '<g id="ink-on-paper">',*marks,'</g>',
         '<g id="cast-shadow" clip-path="url(#paper-receiver)">',
         f'<path d="{shadow}" fill="#714f37" opacity=".36" filter="url(#penumbra)"/>',
         '</g><g id="opaque-spectacles">',*(p for n,p in paths if n in optical_parts),'</g>']
    for i,pts in enumerate(apertures):
        corners=[cam.project(p) for p in pts]
        xs,ys=([p[j] for p in corners] for j in (0,1))
        x,y=min(xs),min(ys)
        w,h=max(xs)-x,max(ys)-y
        def p(u,v): return f'{x+w*u:.2f} {y+h*v:.2f}'
        # Surface glare is a separate optical cue, not a filled opaque lens.
        svg.append(f'<g id="glass-light-{i}" clip-path="url(#aperture-{i})">'
                   f'<path d="{path_data(cam,pts)}" fill="#588487" opacity=".12"/>'
                   f'<path d="M {p(.12,-.15)} L {p(.26,-.15)} L {p(.54,1.1)} L {p(.39,1.1)} Z M {p(.39,-.15)} L {p(.43,-.15)} L {p(.71,1.1)} L {p(.665,1.1)} Z" fill="#fff9db" opacity=".35"/></g>')
    svg.append('</svg>')
    return '\n'.join(svg)+'\n', {'canvas':[800,600], 'view':vars(cam), 'book_splay_at_far_edge':-.43, 'gutter':{'shared_x':0,'length':book.length},
        'optics':optical,'components':m.intents,'projected_faces':len(m.faces),'visible_fill_paths':len(paths),
        'solver':'shared vector_visibility; affine reciprocal depth after perspective projection; opaque geometry only',
        'non_mesh_layers':['desk field','projected paper strokes under the opaque frame','computed drop and cast shadows','clipped translucent lens highlights']}


if __name__ == '__main__':
    main()
