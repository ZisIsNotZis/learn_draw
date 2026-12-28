"""Measure exposed iris outside the scleral opening, including under the lash."""
from itertools import product,combinations
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f, assemble_full
from scripts.vector_visibility import visible_fragments, subtract_convex, overlaps, bbox
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-gaze"))
from containment import inside,crosses,edges

def area(r):
    return abs(sum(x*v-y*u for (x,y,_),(u,v,_) in zip(r,r[1:]+r[:1])))/2

def inspect(side,parts,faces):
    def name(k):
        return "A-"+k+"-"+side
    def ring(k):
        return parts[name(k)].outline
    for k in ("lower-lid","socket"):
        if name(k) not in parts: continue
        lid=ring(k)
        assert not any(crosses(e,h) for e,h in combinations(edges(lid),2))
        assert all(inside(parts["A-face"].outline,p) for p in lid), (k,side,yaw,roll)
    for k in ("iris-deep","pupil"):
        assert all(inside(ring("iris"),p) for p in ring(k)),k
    selected={name(k) for k in ("iris","iris-deep","pupil","glint")}
    rect=bbox([p for t,_,k in faces if k in selected for p in t])
    local=[entry for entry in faces if overlaps(rect,bbox(entry[0])) and max(q[2] for q in entry[0])>=.36-1e-6]
    aperture=[t for t,_,k in local if k==name("eye")]
    assert aperture
    def outside(poly):
        pieces=[poly]
        for tri in aperture:
            pieces=[sub for p in pieces for sub in
                    (subtract_convex(p,tri) if overlaps(bbox(p),bbox(tri)) else [p])]
        return sum(map(area,pieces))
    free=sum(outside(t) for t,_,k in local if k==name("iris"))
    shown=list(visible_fragments(local))
    leak=sum(outside(t) for t,_,k in shown if k in selected)
    for k in ("pupil","glint"):
        before=sum(area(t) for t,_,key in local if key==name(k))
        after=sum(area(t) for t,_,key in shown if key==name(k))
        assert before>0 and abs(after-before)<1e-5,(side,k,before,after)
    if "--strict" in sys.argv:
        assert leak<1e-6,(yaw,roll,side,leak)
    print(yaw,roll,side,round(free,4),round(leak,6),flush=True)

if __name__ == "__main__":
    for yaw,roll in product((32,29,35),(-2,1,4)):
        with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
            scene=f.build()
            faces=assemble_full.scene_faces(scene)
            for side in ("left","right"):
                inspect(side,scene['parts'],faces)
