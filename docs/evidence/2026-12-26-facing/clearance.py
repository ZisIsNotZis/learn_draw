"""Test the swept facing and apron against both windings, including one another."""
from collections import Counter,defaultdict
from itertools import product
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f, assemble_full
from source.parts.frames import face_normal_z
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import depth_plane,intersect

def bounds(t):
    return [(min(q),max(q)) for q in zip(*t)]

def bins(box):
    return product(*(range(int(a//24),int(b//24)+1) for a,b in box[:2]))

def test(targets=None):
    scene=f.build()
    parts=scene['parts']
    assert parts['A-skirt-front'].grid[-1]==parts['A-underskirt'].grid[0]
    buckets=defaultdict(list)
    faces=assemble_full.scene_faces(scene)
    if targets is None: targets=('A-skirt-front','A-underskirt',*(t[0] for t in f.TUCKS))
    pairs=Counter()
    for i,(tri,_,key) in enumerate(faces):
        rect=bounds(tri)
        for cell in bins(rect):
            buckets[cell].append(i)
    boxes=[bounds(t) for t,_,_ in faces]
    for i,(tri,_,key) in enumerate(faces):
        if key not in targets: continue
        rect=boxes[i]
        for j in {n for cell in bins(rect) for n in buckets[cell]}:
            if j==i: continue
            t,_,owner=faces[j]
            if j<i and owner in targets: continue
            if any(b<c or d<a for (a,b),(c,d) in zip(rect,boxes[j])): continue
            if face_normal_z(*t)<0: t=t[::-1]
            plane=depth_plane(t)
            if plane and intersect(tri,t,plane): pairs[key,owner]+=1
    print(dict(pairs),flush=True)
    return not pairs

if __name__ == "__main__":
    far,knee,(x,y)=f.LAYOUT['lap_supports']
    for dx,dy in ([(0,0)] if '--one' in sys.argv else product((0,-8,8),repeat=2)):
        with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
            print(dx,dy,flush=True)
            assert test()
