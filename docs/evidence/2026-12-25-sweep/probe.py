"""Measure actual upper layers inside the former fringe in nine head poses."""
from collections import Counter
from itertools import product
from unittest.mock import patch
from pathlib import Path
import sys
from source.full import figure as f, assemble_full
from source.parts.frames import face_normal_z
from scripts.vector_visibility import bbox,overlaps,visible_fragments,subtract_convex,depth_plane,_clip_halfspace
from scripts.articulated_construction import triangulate_polygon,Point
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import intersect
from importlib.util import spec_from_file_location,module_from_spec

spec=spec_from_file_location('source.full.control',sys.argv[1])
old=module_from_spec(spec)
sys.modules[spec.name]=old
spec.loader.exec_module(old)

def area(r):
    return abs(sum(x*v-y*u for (x,y,_),(u,v,_) in zip(r,r[1:]+r[:1])))/2

key='A-hair-brow-sweep'
for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll),patch.dict(old.LAYOUT,head_turn=yaw,eye_roll=roll):
        scene=f.build()
        parts=scene['parts']
        fan=parts['A-hair-bangs'].outline
        control=old.fringe(old.LAYOUT['bangs_anchors'],depth=old.LAYOUT['bang_depth'])[0]
        lock=parts[key]
        grid=lock.grid
        assert all(face_normal_z(*tri)<0 for tri,_,_ in lock.faces())
        rim=[Point(x,y) for x,y,z in [r[0] for r in grid]+[r[-1] for r in grid[::-1]]]
        triangulate_polygon(rim)
        faces=assemble_full.scene_faces(scene)
        # Include every overlapping face, including those behind the skull.
        box=bbox([(p.u,p.v,0) for p in rim+list(fan[85:156])+list(control[85:156])])
        local=[t for t in faces if overlaps(box,bbox(t[0]))]
        for tri,_,_ in lock.faces():
            z=tri[0][2]
            for other,_,name in local:
                if name==key or not overlaps(bbox(tri),bbox(other)): continue
                if min(p[2] for p in other)<z<max(p[2] for p in other):
                    assert not intersect(tri,other,depth_plane(other)),name
        cutters=[[(p.u,p.v,0) for p in tri] for tri in triangulate_polygon(control)]
        coverage=Counter()
        shown=0
        for poly,_,name in visible_fragments(local):
            if name==key: shown+=area(poly)
            if name=='A-hair-bangs' or not overlaps(box,bbox(poly)): continue
            # Restrict the measurement to the window with complete occluders.
            for axis in (0,1):
                poly=_clip_halfspace(poly,lambda p:p[axis],True,box[axis])
                poly=_clip_halfspace(poly,lambda p:p[axis],False,box[axis+2])
            if not poly: continue
            pieces=[poly]
            for tri in cutters:
                pieces=[q for p in pieces for q in
                        (subtract_convex(p,tri) if overlaps(bbox(p),bbox(tri)) else [p])]
            value=area(poly)-sum(map(area,pieces))
            if value>1e-6: coverage[name]+=value
        assert shown>0
        # Report residual area even for a failed construction, then finish the sweep.
        if any(k.startswith(("A-hair-back","A-hat-")) for k in coverage):
            print("rear exposure",yaw,roll,flush=True)
        print(yaw,roll,round(shown,2),{k:round(v,4) for k,v in coverage.items()},flush=True)
