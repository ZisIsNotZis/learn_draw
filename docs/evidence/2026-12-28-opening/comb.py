"""Measure background between the short return and the longer hair by depth."""
from source.full import figure as f, assemble_full as a
from source.parts.frames import face_normal_z
from unittest.mock import patch

from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import conflicts,intersect,depth_plane,bbox,overlaps
def inspect():
    scene=f.build()
    if f.LAYOUT["head_turn"]==32 and f.LAYOUT["nod"]==12:
        assert not conflicts(scene)
    def field(x,y):
        for name,ring,_ in reversed(scene["field"]):
            if sum(p.u+(q.u-p.u)*(f.HEIGHT-y-p.v)/(q.v-p.v)>x
                   for p,q in zip(ring,ring[1:]+ring[:1])
                   if min(p.v,q.v)<=f.HEIGHT-y<max(p.v,q.v))%2:
                return name
    parts=scene['parts']
    for side,sign in (("under",-1),("top",1)):
        assert all(sign*face_normal_z(*t)>0 for t,_,_ in parts["A-hat-brim-"+side].faces())
    back=parts['A-hair-back']
    curl=parts['A-hair-ear-loop']
    assert all(face_normal_z(*t)>0 for t,_,_ in back.faces())
    assert all(face_normal_z(*t)<0 for t,_,_ in curl.faces())
    root=curl.grid[0][::-1]
    i=back.grid[-1].index(root[0])
    assert root==back.grid[-1][i:i+3]
    triangles=[(t,n) for t,_,n in a.scene_faces(scene)
               if min(p[0] for p in t)<900 and max(p[0] for p in t)>750]
    other=[(t,n,bbox(t),depth_plane(t)) for t,n in triangles if n!="A-hair-ear-loop"]
    hits={n for t,_,_ in curl.faces() for q,n,box,plane in other
          if plane and overlaps(bbox(t),box) and intersect(t,q,plane)}
    assert not hits,hits
    for y in (360,380,400):
        row={x:(-100,'sky') for x in range(750,900)}
        for t,name in triangles:
            hits=[]
            for (x,v,z),(u,w,d) in zip(t,t[1:]+t[:1]):
                if min(v,w)<=f.HEIGHT-y<max(v,w):
                    s=(f.HEIGHT-y-v)/(w-v)
                    hits.append((x+s*(u-x),z+s*(d-z)))
            if not hits: continue
            (x,z),(u,d)=sorted(hits)
            for k in range(max(750,int(x)+1),min(900,int(u)+1)):
                row[k]=max(row[k],(z+(d-z)*(k-x)/(u-x),name))
        tips=[x for x,(_,n) in row.items() if n=='A-hair-ear-loop']
        assert tips,y
        # At high nod the returning tip also crosses this row.
        x=next(k for k in range(min(tips),900) if row[k][1]!="A-hair-ear-loop")
        stop=next(k for k in range(x,900) if row[k][1].startswith("A-hair-"))
        exposed=[k for k in range(x,stop) if row[k][1]=="sky"]
        assert exposed and all(field(k,y)=="A-field-swell" for k in exposed)
        print(y,x,stop-1,len(exposed))
        assert stop>x and row[stop][1].startswith('A-hair-'),(y,x,stop,row[stop])
if __name__=='__main__':
    from itertools import product
    for w,yaw,nod in product((0,.5,1),(29,32,35),(6,9,12)):
        print(w,yaw,nod,flush=True)
        with patch.dict(f.LAYOUT,dict(f.respond(w),head_turn=yaw,nod=nod)):
            inspect()
