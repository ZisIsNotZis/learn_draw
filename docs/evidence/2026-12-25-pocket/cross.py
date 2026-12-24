"""Trace the high fold through the apron, train, arm and hand."""
from collections import Counter
from itertools import product
from pathlib import Path
from unittest.mock import patch
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import depth_plane,intersect
from source.full import figure as f, assemble_full

far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product(range(-8,9,4),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        triangles=[]
        scene=f.build()
        names=set(f.lower_parts())|{"A-arm","A-hand","A-thumb",*(f"A-finger-{i}" for i in range(1,5))}
        for t,_,key in assemble_full.scene_faces(scene):
            if key not in names: continue
            a,b,c=zip(*t)
            if max(a)<f.belt(0,.58)[0]: continue
            triangles.append((min(a),max(a),min(b),max(b),min(c),max(c),key,t))
        live=[]
        hits=Counter()
        for rec in sorted(triangles):
            left,right,low,high,back,front,key,t=rec
            live=[p for p in live if p[1]>left]
            for _,_,lo,hi,z,w,name,q in live:
                if "A-underskirt" not in (key,name): continue
                if high<=lo or hi<=low or back>w or front<z: continue
                plane=depth_plane(q)
                if plane and intersect(t,q,plane): hits[tuple(sorted((key,name)))]+=1
            live.append(rec)
        print(dx,dy,len(triangles),hits,flush=True)
        assert not hits
