"""Check transverse crossings near the far waist, including folds within one garment."""
from collections import Counter
from itertools import product
from pathlib import Path
from unittest.mock import patch
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import depth_plane,intersect
from source.full import figure as f, assemble_full

far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        triangles=[]
        scene=f.build()
        names=set(f.lower_parts())|{"A-far-arm","A-waist-wing"}
        for t,_,key in assemble_full.scene_faces(scene):
            if key not in names: continue
            a,b,c=zip(*t)
            if max(a)<knee[0] or min(a)>f.belt(0,.58)[0] or max(b)<f.HEIGHT-y-dy: continue
            triangles.append((min(a),max(a),min(b),max(b),min(c),max(c),key,t))
        live=[]
        hits=Counter()
        for rec in sorted(triangles):
            left,right,low,high,back,front,key,t=rec
            live=[p for p in live if p[1]>left]
            for _,_,lo,hi,z,w,name,q in live:
                if high<=lo or hi<=low or back>w or front<z: continue
                plane=depth_plane(q)
                if plane and intersect(t,q,plane): hits[tuple(sorted((key,name)))]+=1
            live.append(rec)
        print(dx,dy,len(triangles),hits,flush=True)
        assert not hits
