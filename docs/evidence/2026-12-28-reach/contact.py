"""Vary cuff ease independently of shoulder turn and knee lift. Check arm penetration."""
from itertools import product
from unittest.mock import patch
import math
from source.full import figure as f, assemble_full as a
from scripts.vector_visibility import bbox,overlaps,depth_plane,_clip_halfspace

def common(tri,cloth):
    polygon=list(tri)
    for i,p in enumerate(cloth):
        q,r=cloth[i-2],cloth[i-1]
        def side(v):
            return (q[0]-p[0])*(v[1]-p[1])-(q[1]-p[1])*(v[0]-p[0])
        polygon=_clip_halfspace(polygon,side,side(r)>=0,0.)
        if not polygon: break
    return polygon

def inspect():
    scene=f.build()
    faces=a.scene_faces(scene)
    boxes=[(t,k,bbox(t)) for t,_,k in faces]
    for arm in ('A-far-arm','A-arm'):
        hits={}
        for tri,_,name in faces:
            if name!=arm:continue
            box=bbox(tri)
            for other,key,rect in boxes:
                if key==arm or not overlaps(box,rect):continue
                plane=depth_plane(other)
                if not plane: continue
                u,v,h=plane
                poly=common(tri,other)
                vals=[z-u*x-v*y-h for x,y,z in poly]
                if vals and min(vals)<-1e-8 and max(vals)>1e-8:
                    hits.setdefault(key,[]).extend(f.HEIGHT-y for x,y,z in poly)
        assert not hits,(arm,hits.keys())

def sample(ease):
    orig=f.sleeve._sleeve
    def cut(name,spec,seat):
        if name=='A-left':
            spec=dict(spec,cuff_radius=spec['cuff_radius']*ease)
        return orig(name,spec,seat)
    with patch.object(f.sleeve,'_sleeve',cut):
        parts=f.build()['parts']
        grid=parts['A-far-arm'].grid
        if fixed:
            from source.parts.frames import face_normal_z
            normals=[face_normal_z(*tri) for row,nxt in zip(grid,grid[1:])
                     for l,r,u,v in zip(row,row[1:],nxt,nxt[1:])
                     for tri in ((l,u,v),(l,v,r),(l,u,r),(r,u,v))]
            assert min(normals)*max(normals)>0
        return [row[2] for row in grid]

fixed=hasattr(f,'far_chain')
far,(x,y),hip=f.LAYOUT['lap_supports']
for angle,lift in product((26,31,36),(0,24,48)):
    with patch.dict(f.LAYOUT,turn=angle,lap_supports=(far,(x,y-lift),hip)):
        base,loose=map(sample,(1.,1.2))
        elbow,wrist=base[3],base[-1]
        shift=math.dist(wrist[:2],loose[-1][:2])
        print(angle,lift,'wrist',*(round(q,2) for q in (wrist[0],f.HEIGHT-wrist[1])),
              'ease shift',round(shift,2),'forearm',round(math.dist(elbow[:2],wrist[:2]),2),flush=True)
        if fixed:
            assert max(math.dist(a,b) for a,b in zip(base,loose))<1e-8
            shoulder,joint,target,_=f.far_chain()
            radius=f.chest()[1]
            assert abs(math.dist(shoulder,joint)-2.17*radius)<1e-8
            assert abs(math.dist(elbow[:2],wrist[:2])-1.40*radius)<1e-8
            assert math.dist(joint,(elbow[0],f.HEIGHT-elbow[1]))<1e-8
            assert math.dist(target,(wrist[0],f.HEIGHT-wrist[1]))<1e-8
            inspect()
        else:
            assert shift>30
