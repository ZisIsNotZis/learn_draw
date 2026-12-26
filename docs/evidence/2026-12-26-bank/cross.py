"""Sweep the far knee and test all train, facing and reverse triangles against the lower assembly."""
from collections import Counter
from itertools import product
from pathlib import Path
from unittest.mock import patch
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import depth_plane,intersect
from source.full import figure as f, assemble_full
from scripts.articulated_construction import triangulate_polygon

(x,y),knee,hip=f.LAYOUT['lap_supports']
for dx,dy in product(range(-8,9,4),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=((x+dx,y+dy),knee,hip)):
        triangles=[]
        scene=f.build()
        bank=next(p for name,p,c in f.field() if name=="A-field-bank")
        assert len(triangulate_polygon(bank))==len(bank)-2
        names=set(f.lower_parts())|{"A-arm","A-hand","A-thumb",*(f"A-finger-{i}" for i in range(1,5))}
        for t,_,key in assemble_full.scene_faces(scene):
            if key not in names: continue
            a,b,c=zip(*t)
            triangles.append((min(a),max(a),min(b),max(b),min(c),max(c),key,t))
        live=[]
        hits=Counter()
        for rec in sorted(triangles):
            left,right,low,high,back,front,key,t=rec
            live=[p for p in live if p[1]>left]
            for _,_,lo,hi,z,w,name,q in live:
                if not {"A-fold-cream","A-skirt-teal","A-far-reverse","A-inner-return"}.intersection((key,name)): continue
                if high<=lo or hi<=low or back>w or front<z: continue
                plane=depth_plane(q)
                if plane and intersect(t,q,plane): hits[tuple(sorted((key,name)))]+=1
            live.append(rec)
        print(dx,dy,len(triangles),hits,flush=True)
        assert not hits
