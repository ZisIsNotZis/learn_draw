"""Follow two hair sheets from their fixed stations into the wind."""
from pathlib import Path
from unittest.mock import patch
import sys
import numpy as np
from source.full import figure as f, assemble_full
from source.parts.frames import face_normal_z
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import depth_plane,intersect

rear = 'A-hair-fall-right'
front = 'A-hair-underlock'
names = (rear,rear+'-rim',rear+'-shade',front)

def span(parts,y):
    hits = []
    for part in parts:
        for row,other in zip(part.grid,part.grid[1:]):
            for (x,a,z),(u,b,w) in zip(row,other):
                if min(a,b)<=y<max(a,b):
                    hits.append(x+(u-x)*(y-a)/(b-a))
    return (min(hits),max(hits)) if hits else None

def check(scene):
    faces = [(t,k) for t,_,k in assemble_full.scene_faces(scene)]
    xyz = np.asarray([t for t,k in faces])
    lo,hi = xyz.min(axis=1),xyz.max(axis=1)
    for i,(t,k) in enumerate(faces):
        if k not in names:
            continue
        assert face_normal_z(*t)<0
        possible = np.flatnonzero(((lo<=hi[i])&(hi>=lo[i])).all(axis=1))
        for j in possible:
            if i==j:
                continue
            u,n = faces[j]
            plane = depth_plane(u)
            assert not plane or not intersect(t,u,plane),(k,n,i,j)

if __name__ == "__main__":
    root = Path(sys.argv[1])
    module = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/source/full/figure.py')
    base = {}
    for v in ('drawknee','leetail','fanend','windjoin','windbow','gust'):
        path = root/v/module
        exec(compile(path.read_text(),str(path),'exec'),vars(f))
        for yaw in range(26,37):
            with patch.dict(f.LAYOUT,turn=yaw):
                scene = f.build()
                parts = scene['parts']
                if v=='drawknee':
                    base[yaw] = {k:parts[k].grid for k in names}
                for k in names:
                    changed = v in (('fanend','windjoin','gust') if k==front else ('leetail','windjoin','gust','windbow'))
                    stop = (25 if k==front else 19) if changed else None
                    assert parts[k].grid[:stop]==base[yaw][k][:stop]
                check(scene)
                a,b = [parts[k] for k in names[:-1]],[parts[front]]
                def gap(y):
                    back = span(a,f.HEIGHT-y)
                    near = span(b,f.HEIGHT-y)
                    if back and near:
                        return max(back[0],near[0])-min(back[1],near[1],f.WIDTH)
                samples = [(y,gap(y)) for y in range(680,801)]
                closed = [y for y,g in samples if g is not None and g<0]
                print(v,yaw,*(round(gap(y),2) if gap(y) is not None else '-' for y in (690,735,755)),
                      (min(closed),max(closed)) if closed else '-',flush=True)
