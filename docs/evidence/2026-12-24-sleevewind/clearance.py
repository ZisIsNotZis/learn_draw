"""Measure the visible round-pen clearance and the support hidden by the lock."""
from collections import Counter
from hashlib import sha256
from math import dist
from unittest.mock import patch
from source.full import figure as f,assemble_full
from source.lines import Occluders,visible_runs_of_mark,densify
from scripts.vector_visibility import visible_fragments,bbox,overlaps
import sys

def point_distance(p,a,b):
    u,v=b[0]-a[0],b[1]-a[1]
    t=max(0,min(1,((p[0]-a[0])*u+(p[1]-a[1])*v)/(u*u+v*v)))
    return dist(p[:2],(a[0]+t*u,a[1]+t*v))

def gap(a,b,c,d):
    def side(p,q,r):
        return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    if side(a,b,c)*side(a,b,d)<0 and side(c,d,a)*side(c,d,b)<0:
        return 0
    return min(point_distance(p,u,v) for p,u,v in ((a,c,d),(b,c,d),(c,a,b),(d,a,b)))

key='A-hair-underlock'
targets=('A-right-sleeve','A-right-cuff','A-arm','A-hand')
def areas(world):
    result=Counter()
    for ring,_,name in visible_fragments(world):
        if name in targets:
            result[name]+=abs(sum(x*v-y*u for (x,y,_),(u,v,_) in zip(ring,ring[1:]+ring[:1])))/2
    return result

def measure(yaw):
    scene=f.build()
    faces=assemble_full.scene_faces(scene)
    if yaw==31:
        print('other surfaces',sha256(repr([t for t in faces if t[2] not in (key,key+"-tip")]).encode()).hexdigest())
    lock=scene['parts'][key].grid
    frame=bbox([p for t,_,n in faces if n in targets for p in t])
    nearby=[t for t in faces if overlaps(frame,bbox(t[0]))]
    plain=areas([t for t in nearby if t[2] not in (key,key+"-tip")])
    lit=areas(nearby)
    lost=[plain[n]-lit[n] for n in targets]
    oc=Occluders(faces)
    marks={n:(k,p) for n,_,k,_,p in assemble_full.mark_geometry(scene)}
    k,outline=marks['A-arm-side-1']
    runs=visible_runs_of_mark(outline,oc)
    edges=[path for name,(_,path) in marks.items() if name.startswith(key+"-")]
    arm=densify(outline)
    # Use the first visible arm station through the wrist, including
    # any interrupted length, to detect a strand crossing through the arm.
    line=arm[runs[0][0]:runs[-1][1]+1]
    separation=min(gap(a,b,c,d) for a,b in zip(line,line[1:]) for hair in edges for c,d in zip(hair,hair[1:]))
    width=(f.LINE_POLICY[k][1]+f.LINE_POLICY['hair_edge'][1])/2
    print(yaw,len(runs),*(round(v,2) for v in lost),round(separation-width,2))
    if "--guide" in sys.argv:
        assert separation>width
        assert len(runs)==1 and min(lost[:2])>0
        assert max(map(abs,lost[2:]))<1e-6
        cuff=scene['parts']['A-right-cuff']
        _,_,a,b=map(cuff.frame.support().local_to_world,cuff.outline)
        # A returning tip may extend the strand past its original end.
        # Require one unique interior station centred on the cuff guide.
        target=[u+(v-u)/16 for u,v in zip(a,b)][:2]
        assert sum(dist([(u+v)/2 for u,v in zip(*section)][:2],target)<1e-7
                   for section in lock[1:-1])==1


for yaw in range(26,37):
    with patch.dict(f.LAYOUT,turn=yaw):
        measure(yaw)
