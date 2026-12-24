"""Negative control. Restore opposite diagonals without moving any vertices."""
from collections import Counter
from itertools import product
from pathlib import Path
from unittest.mock import patch
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import depth_plane,intersect
from source.full import figure as f

failed=[]
far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product(range(-8,9,2 if '--dense' in sys.argv else 4),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        triangles=[]
        band=f.turned_band()
        actual=band.faces()
        cols=len(band.grid[0])-1
        turn=(len(band.grid)+1)//2
        # Coincident quads at the hip must have the same projected
        # triangles, with strictly increasing depth away from the fold.
        for j in range(round(cols*f.APRON_LOOP)+1,cols):
            for i in range(turn,len(band.grid)-1):
                def pair(row):
                    k=2*(row*cols+j)
                    return {frozenset(p[:2] for p in tri):{p[:2]:p[2] for p in tri}
                            for tri,_,_ in actual[k:k+2]}
                top,base=pair(i),pair(2*turn-i-1)
                if set().union(*top)!=set().union(*base):
                    continue
                assert set(top)==set(base)
                for tri in top:
                    gaps=[top[tri][p]-base[tri][p] for p in tri]
                    assert min(gaps)>=0 and max(gaps)>0
        for idx,(t,_,_) in enumerate(actual if '--dense' in sys.argv else f.SheetPart.faces(band)):
            key=divmod(idx//2,cols)
            a,b,c=zip(*t)
            if max(a)<f.belt(0,.58)[0] or min(b)>f.HEIGHT-f.belt(1,1)[1]: continue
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
        if hits: failed.append((dx,dy))
print('failures',failed)
assert len(failed)==int(sys.argv[1])
