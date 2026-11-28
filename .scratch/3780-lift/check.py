"""Check lengths, contact, and the finished SVG's depth response; writes no files."""
from math import hypot, isclose
from pathlib import Path
import xml.etree.ElementTree as ET

import scene

TOL = 1e-8
NS = {'s': 'http://www.w3.org/2000/svg'}


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def profile_at(rows, x):
    for (a,z), (b,w) in zip(rows, rows[1:]):
        if a-TOL <= x <= b+TOL:
            return z+(w-z)*(x-a)/(b-a)
    raise ValueError(x)


def cross(a, b, p):
    return (b[0]-a[0])*(p[1]-a[1]) - (b[1]-a[1])*(p[0]-a[0])


def height_at(faces, x, y):
    top = []
    for (a,b,c), _, _ in faces:
        area = cross(a,b,c)
        if not abs(area) > TOL:
            continue
        wa, wb, wc = (cross(p,q,(x,y))/area for p,q in ((b,c),(c,a),(a,b)))
        if min(wa,wb,wc) >= -TOL:
            top.append(wa*a[2]+wb*b[2]+wc*c[2])
    if not top:
        raise ValueError((x,y))
    return max(top)


def crown(height):
    return [f for f in scene.support_faces(height) if f[2] == 'lift crown']


def contact(rows, support):
    # Test the actual tessellated cloth and crown. They are both piecewise linear
    # in x and constant along y within the width of the cloth. The union of their
    # section boundaries is sufficient to detect sinking between cloth vertices.
    xyz = {p for face, _, _ in support for p in face}
    x0, x1 = min(p[0] for p in xyz), max(p[0] for p in xyz)
    xs = {p[0] for p in xyz} | {x for x,_ in rows if x0 <= x <= x1}
    gaps = {x: [profile_at(rows,x)-height_at(support,x,y)
                for y in (-scene.HALF_WIDTH, 0., scene.HALF_WIDTH)] for x in sorted(xs)}
    require(min(v for band in gaps.values() for v in band) >= -TOL, 'cloth penetrates the lift crown')
    return gaps


def screen_gap(faces):
    def y_intersection(tri, x):
        result = []
        for a,b in zip(tri,tri[1:]+tri[:1]):
            if min(a[0],b[0]) <= x <= max(a[0],b[0]):
                if abs(a[0]-b[0]) < TOL:
                    result.extend((a[1],b[1]))
                else:
                    result.append(a[1] + (b[1]-a[1])*(x-a[0])/(b[0]-a[0]))
        return result

    cloth = [tri for tri,_,name in faces if name == 'cloth']
    crown = [tri for tri,_,name in faces if name == 'lift crown']
    gaps = []
    for a in cloth:
        for b in crown:
            # The vertical slices are affine between triangle vertex columns.
            # Test all such columns in the common X range, including its ends.
            for x in {p[0] for p in a+b}:
                upper, lower = y_intersection(a,x), y_intersection(b,x)
                if upper and lower:
                    gaps.append(min(lower)-max(upper))
    return min(gaps)


def mesh():
    output = {}
    lengths = []
    low, high = scene.STATES.values()
    reference = None
    for state, height in scene.STATES.items():
        rows, faces = scene.world(height)
        actual = [hypot(x-a,z-b) for (a,b),(x,z) in zip(rows, rows[1:])]
        lengths.append(sum(actual))
        samples = scene.CLOTH_LENGTH / (2 * scene.SAMPLES)
        require(len(actual) == 2*scene.SAMPLES and max(abs(v-samples) for v in actual) < .003,
                f'{state}: tessellated material intervals stretch or shrink')
        require(sum(actual) <= scene.CLOTH_LENGTH + TOL and scene.CLOTH_LENGTH-sum(actual) < .06,
                f'{state}: tessellated material length changed')
        ledge = [f for f in faces if f[2] == 'end ledge']
        for x,z in (rows[0], rows[-1]):
            for y in (-scene.HALF_WIDTH, 0., scene.HALF_WIDTH):
                require(isclose(z,height_at(ledge,x,y),abs_tol=TOL), f'{state}: cloth misses an end ledge')
        fixed = [(tri,color,name) for tri,color,name in faces if name.startswith('end ')]
        if reference is not None:
            require(fixed == reference, 'fixtures shifted with the center')
        reference = fixed
        screen = scene.projected(faces)
        areas = [cross(*tri) for tri,_,name in screen if name == 'cloth']
        require(all(v > TOL for v in areas) or all(v < -TOL for v in areas),
                f'{state}: cloth projects through itself; one texture clip is no longer enough')
        output[state] = rows, screen
    require(abs(lengths[0]-lengths[1]) < .06,'sampled cloth lengths differ across states')
    print(f'Material: {scene.CLOTH_LENGTH:g} analytic, mesh lengths {lengths[0]:.5f} / {lengths[1]:.5f}; fixed end seats.')

    lower, raised = crown(low), crown(high)
    for (a,c,n),(b,d,m) in zip(lower,raised,strict=True):
        require((c,n) == (d,m) and all((x,y,z+high-low) == q for (x,y,z),q in zip(a,b)),
                'the crossbar is not the same rigid geometry')
    hang, lift = (output[s][0] for s in scene.STATES)
    gap = min(v for band in contact(hang,lower).values() for v in band)
    require(gap > 0, 'the lowered crown should be entirely detached')
    apparent = screen_gap(output['hung'][1])
    require(apparent > 8, f'lowered crown needs a visible gap in projection: {apparent:.3f}px')
    raised_gap = contact(lift,raised)
    require(max(map(abs,raised_gap[0.])) < TOL and min(
            v for x,band in raised_gap.items() if x != 0 for v in band) > TOL,
            'only the material midpoint should contact the actual ridge across its width')
    middle = scene.SAMPLES
    require(len([i for i in range(1,len(hang)-1) if hang[i-1][1] > hang[i][1] < hang[i+1][1]]) == 1,
            'free cloth must have a single valley')
    require(min(z for _,z in lift[:middle]) < lift[0][1]-12 and
            min(z for _,z in lift[middle+1:]) < lift[-1][1]-12,
            'raised cloth needs two separately sagging spans')
    # Move only the support down, keeping the solved cloth frozen: separation
    # must appear. Re-running the same solve at that height follows the ridge.
    offset = 8.
    detached = min(v for band in contact(lift,crown(high-offset)).values() for v in band)
    follow = scene.cloth_sections(high-offset)
    require(isclose(detached,offset,abs_tol=TOL) and follow[middle] == (0.,high-offset),
            'contact negative control or automatic following failed')
    print(f'Lowered gap {gap:.5f} ({apparent:.3f}px in projection); raised full-width ridge contact only; lowered-only control gap {detached:g}.')
    return output['lifted']


def fragment_index(svg):
    root = ET.fromstring(svg)
    entries = []
    cloth = []
    for el in root.findall('s:path',NS):
        if not el.get('id','').startswith('fill-'):
            continue
        name, d = el.get('data-component'), el.get('d')
        if name == 'cloth':
            cloth.append(d)
        for sub in d.split('Z'):
            xy = [float(v) for v in sub.split() if v not in ('M','L')]
            if len(xy) >= 6:
                poly = list(zip(xy[::2],xy[1::2]))
                area = sum(cross(poly[0], a, b) for a,b in zip(poly[1:],poly[2:]))
                if area > TOL:
                    entries.append((name, poly))
    clip = root.find("s:defs/s:clipPath[@id='cloth-window']/s:path",NS)
    require(clip is not None and clip.get('d') == ''.join(cloth),
            'the woven overlay must use the depth-clipped fabric silhouette')
    return entries


def winners(index, p):
    return {name for name,poly in index
            if all(min(v[k] for v in poly) <= p[k] <= max(v[k] for v in poly) for k in (0,1))
            and all(cross(a,b,p) >= -TOL for a,b in zip(poly,poly[1:]+poly[:1]))}


def depth(rows, screen):
    shifted = [(tuple((x,y,z-150) for x,y,z in tri) if name == 'cloth' else tri, color, name)
               for tri,color,name in screen]
    frozen = Path(scene.__file__).with_name('lifted.svg').read_text(encoding='utf-8')
    before = fragment_index(frozen)
    after = fragment_index(scene.svg(rows,shifted))
    p, q = (481.5,148.5), (512.5,104.5)
    require(winners(before,p) == {'cloth'} and winners(after,p) == {'lift crown'},
            f'{p}: moving only cloth depth should uncover the original crown: {winners(before,p)} → {winners(after,p)}')
    require(winners(before,q) == winners(after,q) == {'lift crown'},
            f'{q}: visibly exposed crown should be unchanged: {winners(before,q)} → {winners(after,q)}')
    print(f'SVG depth only: {p} cloth → lift crown; exposed crown at {q} unchanged; cloth pattern clips follow.')


if __name__ == '__main__':
    depth(*mesh())
