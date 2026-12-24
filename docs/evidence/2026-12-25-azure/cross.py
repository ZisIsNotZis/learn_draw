"""Check transverse crossings on the flank, including folds within one garment."""
from collections import Counter
from itertools import product
from pathlib import Path
from unittest.mock import patch
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import depth_plane,intersect
from source.full import figure as f

far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        axis=f.belt(.5,1)[0]
        triangles=[]
        for key,part in f.lower_parts().items():
            for t,_,_ in part.faces():
                a,b,c=zip(*t)
                if max(a)<axis or max(b)<f.HEIGHT-y-dy or min(b)>f.HEIGHT-f.belt(1,1)[1]: continue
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
