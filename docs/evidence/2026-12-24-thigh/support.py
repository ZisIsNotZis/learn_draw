"""Test loaded edges on the established 33 knee and hip perturbations."""
from unittest.mock import patch
from itertools import product
from hashlib import sha256
from source.full import figure as f
from source.parts.frames import face_normal_z
from source.lines import Occluders,visible_runs_of_mark,densify

far,knee,hip=f.LAYOUT["lap_supports"]
for dx,hx,hy in [(i,0,0) for i in range(-12,13)]+[(0,x,y) for x,y in product((-8,0,8),repeat=2) if x or y]:
    supports=far,(knee[0]+dx,knee[1]),(hip[0]+hx,hip[1]+hy)
    with patch.dict(f.LAYOUT,lap_supports=supports,seat_depth=f.LAYOUT["seat_depth"]-hx):
        parts=f.build()["parts"]
        marks={n:p for n,k,_,p,_ in f.lap_marks(parts)}
        ridge=marks["A-skirt-ridge"]
        fall=marks["A-skirt-valley-knee"]
        assert ridge[-1]==fall[0]
        tri=[face for k,part in parts.items() if k.startswith(("A-fold-","A-skirt-","A-underskirt","A-far-reverse")) for face in part.faces()]
        bad=[k for t,_,k in tri if k!="A-underskirt" and face_normal_z(*t)<=0]
        occ=Occluders([face for face in tri if any(p[1]>=f.HEIGHT-900 for p in face[0])])
        runs=visible_runs_of_mark(ridge,occ)
        end=runs[-1][-1]==len(densify(ridge))-1 and not occ.occluded(*fall[0])
        train=parts["A-skirt-teal"].grid
        apron=parts["A-skirt-front"].grid
        fixed=train[f.TRAIN_BEND+1:],apron[0],ridge,fall
        print(dx,hx,hy,len(bad),len(runs),int(end),sha256(repr(fixed).encode()).hexdigest(),flush=True)
