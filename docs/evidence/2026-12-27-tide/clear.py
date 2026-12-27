"""Check the cool light against the projected outside edge of the forearm."""
from pathlib import Path
from unittest.mock import patch
from itertools import product
from source.full import figure as f

def banks(rows):
    return [(x,y,u,v) for (x,y),(u,v) in zip(rows,rows[1:]) if y!=v]

def margin(a,b):
    x,y,u,v=a
    p,q,r,s=b
    lo=max(min(y,v),min(q,s))
    hi=min(max(y,v),max(q,s))
    if hi>=lo:
        for k in (lo,hi):
            yield (p+(r-p)*(k-q)/(s-q)-x-(u-x)*(k-y)/(v-y),k)

mint=next(light['rim'] for light in f.stream_lights() if light['name']=='A-mint-stream')
rim=banks(mint+mint[:1])
far,knee,(x,y)=f.LAYOUT['lap_supports']
for turn,dx,dy in product((26,31,36),(-8,0,8),(-8,0,8)):
    with patch.dict(f.LAYOUT,turn=turn,lap_supports=(far,knee,(x+dx,y+dy)),
                    seat_depth=f.LAYOUT['seat_depth']-dx):
        p=f.build()['parts']
        arm=p['A-arm'].grid
        edge=[(u,f.HEIGHT-v) for row in arm for u,v,_ in [row[-1]]]
        gap,level=min(g for a in banks(edge) for b in rim for g in margin(a,b))
        print(turn,dx,dy,round(gap,2),round(level,2),flush=True)
        assert gap>0
