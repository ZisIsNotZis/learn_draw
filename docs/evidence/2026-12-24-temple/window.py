"""Read the owner of each surface inside the rising tip at the collar."""
from itertools import groupby
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f, assemble_full
from scripts.vector_visibility import depth_plane
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import inside

def section(faces,y):
    hits = {x:[] for x in range(760,861)}
    height = f.HEIGHT-y
    for tri,_,key in faces:
        xs,ys,_ = zip(*tri)
        if not min(ys)<=height<=max(ys) or max(xs)<760 or min(xs)>860:
            continue
        plane = depth_plane(tri)
        if not plane:
            continue
        a,b,c = plane
        for x,stack in hits.items():
            if not min(xs)<=x<=max(xs):
                continue
            def side(p,q):
                return (q[0]-p[0])*(height-p[1])-(q[1]-p[1])*(x-p[0])
            signs = [side(p,q) for p,q in zip(tri,tri[1:]+tri[:1])]
            if not min(signs)<0<max(signs):
                stack.append((a*x+b*height+c,key))
    def owner(x):
        return max(hits[x],default=(0,"field"))[1]
    return [(k,g[0],g[-1]) for k,it in groupby(hits,owner) if (g:=list(it))]

hook = 'A-hair-shoulder-loop'
for turn in range(26,37):
    with patch.dict(f.LAYOUT, turn=turn):
        scene = f.build()
        parts = scene['parts']
        root = parts[hook].grid[0]
        assert all(inside(parts['A-hair-temple'].outline, f.Point(x,y)) for x,y,z in root)
        faces = assemble_full.scene_faces(scene)
        for y in (400,408,416,424,432,440):
            runs = section(faces,y)
            banks = [i for i,r in enumerate(runs) if r[0]==hook]
            width = 0
            if len(banks)==2:
                width = sum(b-a+1 for k,a,b in runs[banks[0]+1:banks[1]]
                            if k in ('A-collar-right','A-bodice-upper'))
            print(turn,y,len(banks),width)
