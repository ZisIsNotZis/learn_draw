"""Test joint, collar support, hair winding and projected negative space."""
from source.full import figure as f
from source.parts.frames import face_normal_z
from source.parts import families
from source.lines import Occluders,densify
from unittest.mock import patch
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import inside

for yaw in (29,32,35):
    for roll in (-2,1,4):
        with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
            parts=f.build()["parts"]
            assert all(face_normal_z(*t)>0 for t,_,_ in parts["A-hair-back"].faces())
            ring=parts["A-neck"].outline
            assert len(set(ring)&set(parts["A-face"].outline))>=3
            left,right=(parts["A-collar-"+side].outline for side in ("left","right"))
            n=len(families._bezier(*((0,0),)*4))
            misses=[(i,t) for i in range(1,n) for t in (.02,.25,.5,.75,.98)
                    if not inside(ring,f.Point(left[i].u*(1-t)+right[i].u*t,
                                                left[i].v*(1-t)+right[i].v*t))]
            print(yaw,roll,"collar misses",misses)
            assert not misses
s=f.build()
skirt=Occluders(s["parts"]["A-skirt-teal"].faces())
tips=[pts for name,_,_,pts,_ in s["sheet_marks"] if name.endswith("-tip")]
assert len(tips)==5 and all(skirt.occluded(*p) for pts in tips for p in densify(pts))
if len(sys.argv)==1:
    raise SystemExit

def profile(svg):
    paths=[]
    for e in ET.parse(svg).iter():
        if e.get("data-part"):
            for ring in e.get("d").split("Z"):
                pts=[tuple(map(float,t.split(","))) for t in ring.split() if "," in t]
                paths.extend((a,b,c,d,e.get("data-part")) for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1]))
    x,y=f.head_ring()[0]
    result=[]
    for level in (380,383,386,389):
        spans={}
        for a,b,c,d,name in paths:
            if min(b,d)<=level<max(b,d):
                spans.setdefault(name,[]).append(a+(c-a)*(level-b)/(d-b))
        runs=[]
        for name,xs in spans.items():
            xs.sort()
            assert len(xs)%2==0
            runs.extend((a,b,name) for a,b in zip(xs[::2],xs[1::2]) if b-a>.001)
        a=max((b for u,b,_ in runs if b<x),default=0)
        b=min((u for u,v,_ in runs if u>x),default=f.WIDTH)
        if any(u<=x<=v for u,v,_ in runs):
            a=b=x
        print(level,"gap around chin",round(a,2),round(b,2),round(b-a,2))
        result.append(b-a)
    return result

before,after=map(profile,sys.argv[1:])
assert after[0]>before[0]
