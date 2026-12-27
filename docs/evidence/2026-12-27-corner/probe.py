"""Trace the cuff lock independently of the teacher and foreground light."""
from source.full import figure as f
from source.parts.frames import face_normal_z
from scripts.articulated_construction import triangulate_polygon
from itertools import product
from unittest.mock import patch

def inspect():
    part=f.build()['parts']['A-hair-underlock']
    assert all(face_normal_z(*tri)<0 for tri,_,_ in part.faces())
    a,b=zip(*part.grid)
    ring=[f.Point(x,f.HEIGHT-y) for x,y,_ in a+b[::-1]]
    assert len(triangulate_polygon(ring))==len(ring)-2
    def cuts(y):
        return sorted(round(p.u+(q.u-p.u)*(y-p.v)/(q.v-p.v),1)
                      for p,q in zip(ring,ring[1:]+ring[:1])
                      if min(p.v,q.v)<=y<max(p.v,q.v))
    return [cuts(y) for y in range(800,1021,20)]

if __name__=='__main__':
    for y,bank in zip(range(800,1021,20),inspect()): print(y,bank)
    for yaw,roll,nod in product((29,32,35),(-2,1,4),(12,9,6)):
        with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll,nod=nod):
            banks=inspect()
            print(yaw,roll,nod,banks[4],banks[-1])
