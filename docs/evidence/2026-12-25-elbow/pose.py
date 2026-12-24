"""Check arm clearance, elbow orientation and the wrist seam under perturbation."""
from pathlib import Path
from unittest.mock import patch
import numpy as np
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import bbox, overlaps, depth_plane, intersect
from source.full import figure as f, assemble_full
from source.parts.frames import face_normal_z

from itertools import product

def check(turn, dx, dy):
    far, knee, (x, y) = f.LAYOUT["lap_supports"]
    with patch.dict(f.LAYOUT, turn=turn, lap_supports=(far,knee,(x+dx,y+dy)),
                    seat_depth=f.LAYOUT["seat_depth"]-dx):
        scene = f.build()
        arm = scene["parts"]["A-arm"]
        grid = arm.grid
        assert grid[-1] == scene["parts"]["A-hand"].grid[0]
        cuff = scene["parts"]["A-right-cuff"]
        _, _, c, d = map(cuff.frame.support().local_to_world, cuff.outline)
        axis = np.subtract(grid[2][2], grid[0][2])[:2]
        rim = np.subtract(c,d)[:2]
        dot = np.dot(axis, rim)
        if "--aligned" in sys.argv:
            assert abs(dot)<1e-8
        if "--turned" in sys.argv:
            assert grid[2][0][1]>grid[2][-1][1]
        faces=assemble_full.scene_faces(scene)
        bounds=[(tri,name,bbox(tri),depth_plane(tri)) for tri,_,name in faces
                if name!=arm.name]
        vertices=np.asarray([item[0] for item in bounds])
        lo,hi=vertices.min(axis=1),vertices.max(axis=1)
        hits={}
        for tri,_,_ in arm.faces():
            assert face_normal_z(*tri)>0
            box=bbox(tri)
            # Reject disjoint boxes in all three axes before polygon clipping.
            ids=np.flatnonzero(((hi>=np.min(tri,axis=0)) &
                                (lo<=np.max(tri,axis=0))).all(axis=1))
            for idx in ids:
                other,name,rect,plane=bounds[idx]
                if plane and overlaps(box,rect):
                    if intersect(tri,other,plane):
                        hits[name]=hits.get(name,0)+1
        assert not hits, (turn,dx,dy,hits)
        print(turn, dx, dy, round(dot,2), hits)
        if turn==31 and not dx and not dy:
            for row in grid[:4]:
                print([(round(x,1),round(f.HEIGHT-y,1)) for x,y,_ in row[::2]])

for t in range(26,37):
    check(t,0,0)
for dx,dy in product((-8,0,8),repeat=2):
    if dx or dy:
        check(31,dx,dy)
