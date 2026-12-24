"""Compare the two sheets to the original silhouette through head and shoulder motion."""
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from pathlib import Path
import sys
from unittest.mock import patch

from source.full import figure as f, assemble_full
from scripts.vector_visibility import visible_fragments, bbox, overlaps, depth_plane

root = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(root/d) for d in ('2026-12-16-gaze', '2026-12-16-hat')]
from containment import edges, crosses, inside
from crossings import intersect

spec = spec_from_file_location('source.full.control', sys.argv[1])
old = module_from_spec(spec)
sys.modules[spec.name] = old
spec.loader.exec_module(old)
front, rear = 'A-hair-bangs', 'A-hair-temple'

def areas(faces):
    result = Counter()
    for ring, _, key in visible_fragments(faces):
        result[key] += abs(sum(x*v-y*u for (x,y,_),(u,v,_) in
                               zip(ring,ring[1:]+ring[:1])))/2
    return result

def check():
    scene = f.build()
    parts = scene['parts']
    ref = old.build()['parts'][front].outline
    rings = [parts[k].outline for k in (front,rear)]
    boundary = set().union(*(edges(ring) for ring in rings))
    assert set(edges(ref)) <= boundary
    for ring in rings:
        assert not any(crosses(a,b) for a,b in combinations(edges(ring),2))
        for key, part in parts.items():
            if key.startswith(('A-eye-', 'A-lash-')):
                assert not any(inside(ring,p) for p in part.outline), key
                assert not any(crosses(a,b) for a,b in product(edges(ring),edges(part.outline))), key
    faces = assemble_full.scene_faces(scene)
    hair = [t for t in faces if t[2] in (front,rear)]
    nearby = [t for t in faces if min(p[2] for p in t[0]) <= .396 and max(p[2] for p in t[0]) >= .390]
    for tri, _, key in hair:
        box = bbox(tri)
        for other, _, name in nearby:
            if key != name and overlaps(box,bbox(other)) and depth_plane(other):
                assert not intersect(tri,other,depth_plane(other)), (key,name)
    area = areas(hair)
    expected = abs(sum(a.u*b.v-b.u*a.v for a,b in edges(ref)))/2
    assert abs(sum(area.values())-expected)<1e-5, (area,expected)
    hidden = areas([t for t in hair if t[2]==rear])[rear]-area[rear]
    assert min(hidden,area[rear])>0
    return round(hidden,1),round(area[rear],1)

poses = product((29,32,35),(-2,1,4),range(26,37))
for yaw,roll,turn in sorted(poses):
    params = dict(head_turn=yaw,eye_roll=roll,turn=turn)
    with patch.dict(f.LAYOUT,**params), patch.dict(old.LAYOUT,**params):
        print(yaw,roll,turn,*check())
