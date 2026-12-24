"""Check the fork as one surface with two free tips, including the root split."""
from collections import Counter
from hashlib import sha256
from math import dist
from unittest.mock import patch
from source.full import figure as f,assemble_full
from source.parts.frames import face_normal_z

key='A-hair-underlock'
for yaw in range(26,37):
    with patch.dict(f.LAYOUT,turn=yaw):
        scene=f.build()
        p=scene['parts']
        main,tip=p[key],p[key+'-tip']
        assert main.grid[0]==p['A-hair-fall-right-shade'].grid[6]
        split,end=tip.grid[0]
        fork=next(i for i,row in enumerate(main.grid) if row[-1]==split)
        start=main.grid[fork][0]
        assert abs(dist(start,split)+dist(split,end)-dist(start,end))<1e-9
        tris=main.faces()+tip.faces()
        assert all(face_normal_z(*t)<0 for t,_,_ in tris)
        edges=Counter(e for t,_,_ in tris for e in zip(t,t[1:]+t[:1]))
        for a,b in [(start,split),(split,end)]:
            assert edges[a,b]==edges[b,a]==1
        assert max(edges.values())==1
        # One simple free boundary and no holes in the joined strip.
        free={a:b for a,b in edges if (b,a) not in edges}
        assert len(free)==sum((b,a) not in edges for a,b in edges)
        v=main.grid[0][0]
        root=v
        while free: v=free.pop(v)
        assert root==v
        assert len({a for a,b in edges})-len({frozenset(e) for e in edges})+len(tris)==1
        # The shorter branch must terminate over sleeve, well before the cuff.
        last=max(f.HEIGHT-a[1] for a in tip.grid[-1])
        cuff=p['A-right-cuff']
        high=min(f.HEIGHT-cuff.frame.support().local_to_world(q)[1] for q in cuff.outline)
        assert last<high
        world=assemble_full.scene_faces(scene)
        print(yaw,fork,round(last,2),round(high-last,2),sha256(repr(world).encode()).hexdigest())
