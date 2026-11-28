"""Independent geometry checks on the replayed SVG; no rasterization."""
import argparse
from math import isclose
from pathlib import Path
import re
import xml.etree.ElementTree as ET

import draw_ray as d

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--base', type=Path, required=True, help='clean checkout of the pinned release')
parser.add_argument('--svg', type=Path, required=True, help='SVG reproduced by draw_ray.py')
args = parser.parse_args()
BASE = args.base.resolve(strict=True)
d.bind_release(BASE)
from scripts import articulated_construction as ac, articulated_line_visibility as al, vector_visibility as vv

for mod in (ac, al, vv):
    assert Path(mod.__file__).resolve().is_relative_to(BASE)
    print('module:', mod.__file__)
for name in ('Point', 'SupportFrame', 'Camera', 'Component', 'component_faces', 'visible_scene_regions', 'visible_segment_spans'):
    assert getattr(d, name) is getattr(al if name == 'visible_segment_spans' else ac, name)
assert ac.visible_regions is vv.visible_regions

camera = d.camera_for_both()
rays = [d.Ray(t) for t in (.06, .495, .93)]
for r in rays:
    r.skin(camera)
    r.tail()
    r.marks()
assert rays[0].rows == rays[1].rows == rays[2].rows
assert all(len(r.grid) == 53 for r in rays)
root_rows = [i for i, u in enumerate(rays[0].rows) if abs(u) <= 1]
assert len(root_rows) == 13
assert all(len({r.grid[i] for r in rays}) == 1 for i in root_rows)
components = [{c.name: c for c in r.components} for r in rays]
for samples in zip(*(r.components for r in rays)):
    assert len({(c.name, c.intent, c.outline) for c in samples}) == 1
for name, coords in [('left tip', [r.grid[0][4] for r in rays]),
                     ('right tip', [r.grid[-1][4] for r in rays]),
                     ('tail end', [components_i['tail.33.0'].world_outline()[2] for components_i in components])]:
    assert len(set(coords)) == 3
    print(name, [tuple(round(x, 5) for x in camera.project(p)) for p in coords])
assert len({r.tail_contact for r in rays}) == 1
for r in rays:
    assert any(r.tail_contact in c.world_outline() for c in r.components if c.name.startswith('disk.'))
    assert any(r.tail_contact in c.world_outline() for c in r.components if c.name.startswith('tail.'))
# Track one actual ink stroke: color, style, facet ownership stay fixed as 3D carriers move.
wing = [r.strokes[34] for r in rays]
assert len({(s.color, s.width, s.opacity, tuple(owner for a, b, owner in s.segments)) for s in wing}) == 1
assert len({s.segments for s in wing}) == 3
print('one-drive: fixed root, stable facet IDs, both tips/tail/mapped leading-edge ink move')


def weights(p, tri):
    (x,y), ((ax,ay,*_), (bx,by,*_), (cx,cy,*_)) = p, tri
    det = (bx-ax)*(cy-ay) - (by-ay)*(cx-ax)
    if abs(det) < 1e-13:
        return (-1.,)*3
    u = ((x-ax)*(cy-ay) - (y-ay)*(cx-ax))/det
    v = ((bx-ax)*(y-ay) - (by-ay)*(x-ax))/det
    return 1-u-v,u,v


def depth_candidates(p, faces):
    candidates = []
    for tri, fill, name in faces:
        w = weights(p, tri)
        if min(w) > -1e-8:
            candidates.append((sum(a*v[2] for a,v in zip(w,tri)), min(w), name, fill))
    return sorted(candidates)


def in_path(p, path):
    for subpath in path.split('M')[1:]:
        nums = [float(v) for v in re.findall(r'[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?', subpath)]
        poly = tuple(zip(nums[::2], nums[1::2]))
        if not poly or not all(min(v[k] for v in poly) <= p[k] <= max(v[k] for v in poly) for k in (0,1)):
            continue
        if abs(sum(x1*y2-x2*y1 for (x1,y1),(x2,y2) in zip(poly,poly[1:]+poly[:1]))) < 1e-14:
            continue
        crosses = [(x2-x1)*(p[1]-y1)-(y2-y1)*(p[0]-x1)
                   for (x1,y1),(x2,y2) in zip(poly,poly[1:]+poly[:1])]
        if crosses and (min(crosses) >= -1e-12 or max(crosses) <= 1e-12):
            return True
    return False


class FlipDepth:
    # Keep projection XY and shading inputs exactly; invert projected z only.
    depth = camera.depth

    @staticmethod
    def project(p):
        x,y,z = camera.project(p)
        return x,y,-z


def painted_pairs(svg):
    group = next(g for g in svg.iter() if g.get('clip-path') == 'url(#silhouette0.93)')
    return [(p.get('d'), p.get('fill')) for p in group]


ray = rays[-1]
faces = d.component_faces(ray.components, camera)
flipped_faces = d.component_faces(ray.components, FlipDepth())
assert len(faces) == len(flipped_faces)
for (tri, fill, name), (other_tri, other_fill, other_name) in zip(faces, flipped_faces):
    assert (fill, name) == (other_fill, other_name)
    assert tuple((x,y,-z) for x,y,z in tri) == other_tri
regions = d.visible_scene_regions(ray.components, camera)
flipped_regions = d.visible_scene_regions(ray.components, FlipDepth())
assert painted_pairs(ET.parse(args.svg).getroot()) == [(p,c) for p,c,n in regions]
flip_render = ET.fromstring('<svg>' + d.ray_svg(.93, FlipDepth()) + '</svg>')
assert painted_pairs(flip_render) == [(p,c) for p,c,n in flipped_regions]


def winners(p, regs):
    return [(n,c) for path,c,n in regs if in_path(p,path)]


# At mesh face centroids, require overlap well inside both faces and away from z ties.
overlap = None
control = None
for tri, fill, name in reversed(faces):
    p = tuple(sum(v[k] for v in tri)/3 for k in (0,1))
    candidates = depth_candidates(p, faces)
    if len(candidates) == 1 and name.startswith('disk.') and control is None:
        control = p, candidates[0]
    if (len(candidates) == 2 and min(c[1] for c in candidates) > .14
            and abs(candidates[0][0]-candidates[1][0]) > .04
            and all(c[2].startswith('disk.') for c in candidates)):
        overlap = p, candidates
        break
assert overlap and control
p, (far, near) = overlap
assert winners(p, regions) == [near[2:]]
assert winners(p, flipped_regions) == [far[2:]]
q, sole = control
assert winners(q, regions) == winners(q, flipped_regions) == [sole[2:]]
print('actual fill overlap', p, 'far then near', far, near, 'winner swaps; isolated control', q, sole[2], 'unchanged')

# Separate synthetic fill + clipped-ink counterfactual using fixed XY and face order.
cam = d.Camera((1,0,0), (0,1,0), (0,0,1))
def tri(name, o, a, b, color):
    support = d.SupportFrame(name, 'probe', o, a, b)
    return d.Component(name, 'probe', support, (d.Point(0,0), d.Point(1,0), d.Point(0,1)), color)

owner = tri('owner', (0,0,0), (4,0,0), (0,4,0), '#112233')
for z, expected in [(1, 'blocker'), (-1, 'owner')]:
    blocker = tri('blocker', (1,0,z), (2,0,0), (0,2,0), '#334455')
    comps = owner, blocker
    regions = d.visible_scene_regions(comps, cam)
    assert [name for name, _ in winners((1.25,1),regions)] == [expected]
    assert winners((.25,1),regions) == [('owner','#112233')]
    spans = d.visible_segment_spans((0,1,0), (2.5,1,0), d.component_faces(comps,cam), 'owner')
    print('synthetic z', z, 'overlap winner', expected, 'owner mark spans', spans)
    expected_spans = ((0., .4), (.8, 1.)) if z == 1 else ((0., 1.),)
    assert len(spans) == len(expected_spans)
    assert all(isclose(a, b, rel_tol=0., abs_tol=1e-9)
               for span, expected_span in zip(spans, expected_spans)
               for a, b in zip(span, expected_span))
