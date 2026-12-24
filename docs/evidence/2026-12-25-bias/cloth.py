"""Check the whole swept gather, including the section left of the belt centre."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import depth_plane, intersect
from source.full import figure as f, assemble_full
from source.parts.frames import face_normal_z

far,knee,hip=f.LAYOUT["lap_supports"]
for joint,steps in (("hip",product((0,-8,8),repeat=2)),
                    ("knee",product((-12,-6,0,6,12),(-8,0,8)))):
    for dx,dy in steps:
        a,b=hip if joint=="hip" else knee
        moved=(a+dx,b+dy)
        hips=joint=="hip"
        with patch.dict(f.LAYOUT,lap_supports=(far,knee,moved) if hips else (far,moved,hip),
                        seat_depth=f.LAYOUT["seat_depth"]-(dx if hips else 0)):
            scene=f.build()
            parts=scene["parts"]
            grid=parts["A-skirt-front"].grid
            band={p for row in grid for p in row[15:48]}
            strip=parts["A-fold-mint"].grid
            assert all(row[35:38]==s for row,s in zip(grid,strip))
            records=[]
            for tri,_,name in assemble_full.scene_faces(scene):
                subject=name in ("A-skirt-front","A-fold-mint") and any(p in band for p in tri)
                if subject:
                    assert face_normal_z(*tri)>0,(joint,dx,dy,name,tri)
                x,y,z=zip(*tri)
                records.append((min(x),max(x),min(y),max(y),min(z),max(z),subject,name,tri))
            active=[]
            hits=Counter()
            for r in sorted(records,key=lambda t:t[0]):
                left,right,low,high,back,front,test,key,tri=r
                active=[q for q in active if q[1]>left]
                for _,_,lo,hi,z,w,other,name,t in active:
                    if not (other or test) or high<=lo or hi<=low or back>w or front<z:
                        continue
                    if face_normal_z(*t)<0:
                        t=t[::-1]
                    plane=depth_plane(t)
                    if plane and intersect(tri,t,plane):
                        hits[tuple(sorted((name,key)))]+=1
                active.append(r)
            count=sum(r[6] for r in records)
            print(joint,dx,dy,count,hits,flush=True)
            assert count==56*34*2 and not hits
