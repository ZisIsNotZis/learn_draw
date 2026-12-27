"""Check field contours through moving supports and fixed camera lights."""
from itertools import combinations,product
from pathlib import Path
from unittest.mock import patch
import sys
from source.full import figure as f
from scripts.articulated_construction import triangulate_polygon
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import edges,crosses

def simple(name,rim):
    assert not any(crosses(a,b) for a,b in combinations(edges(rim),2)),name
    assert len(triangulate_polygon(rim))==len(rim)-2,name

def spans(rim,y):
    cuts=sorted(x+(y-v)*(u-x)/(h-v) for (x,v),(u,h) in zip(rim,rim[1:]+rim[:1])
                if min(v,h)<=y<max(v,h))
    return [(round(a),round(b)) for a,b in zip(cuts[::2],cuts[1::2])]

lights=f.stream_lights()
for light in lights:
    simple(light['name'],[f.Point(*p) for p in light['rim']])
    if light['name']=='A-mint-stream':
        for y in (760,790,810,840,860,880,900,920,940,960,980,1000,1020):
            print(y,spans(light['rim'],y))

far,knee,hip=f.LAYOUT['lap_supports']
for i,(x,y) in enumerate((far,knee,hip)):
    for dx,dy in product((0,-8,8),repeat=2):
        supports=[far,knee,hip]
        supports[i]=(x+dx,y+dy)
        with patch.dict(f.LAYOUT,lap_supports=tuple(supports)):
            for name,rim,_ in f.field():
                simple(name,rim)
            assert lights==f.stream_lights()
            print(i,dx,dy,flush=True)
