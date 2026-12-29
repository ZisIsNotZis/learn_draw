"""Verify the cheek, neck and ear share a seam and the curl stays unfolded."""
from source.full import figure as f
from source.parts.frames import face_normal_z
from unittest.mock import patch
from scripts.articulated_construction import triangulate_polygon
for step in range(9):
    with patch.dict(f.LAYOUT,f.respond(step/8)):
        parts=f.build()['parts']
        face,neck,ear=[parts['A-'+name].outline for name in ('face','neck','near-ear')]
        assert all(p in face for p in neck[:8]+ear[:8])
        assert neck[0]==ear[7]
        assert f.full(*f.jaw_hinge()) in neck[:8]
        lock=parts['A-hair-lock-right']
        assert all(face_normal_z(*tri)<0 for tri,_,_ in lock.faces())
        a,b=zip(*lock.grid)
        ring=[f.Point(x,y) for x,y,_ in a+b[::-1]]
        for outline in [face,neck,ear,ring]:
            triangles=triangulate_polygon(outline)
            def area(r):
                return abs(sum(p.u*q.v-p.v*q.u for p,q in zip(r,r[1:]+r[:1])))
            assert abs(sum(area(t) for t in triangles)-area(outline))<1e-5
        print(step,f.jaw_hinge())
