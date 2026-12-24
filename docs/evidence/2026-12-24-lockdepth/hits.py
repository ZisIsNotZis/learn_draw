"""Check the new branch against competing surfaces as the chest turns."""
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f,assemble_full
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import bbox,overlaps,depth_plane,intersect

for turn in (26,31,36):
    with patch.dict(f.LAYOUT,turn=turn):
        scene=f.build()
        p=scene["parts"]
        fan=p["A-hair-fall-right-shade"].grid
        lock=p["A-hair-underlock"]
        assert lock.grid[0]==fan[len(fan)//4]
        assert p["A-arm"].grid[-1]==p["A-hand"].grid[0]
        others=[]
        for tri,_,name in assemble_full.scene_faces(scene):
            if name==lock.name:
                continue
            plane=depth_plane(tri)
            if plane:
                others.append((tri,name,bbox(tri),plane))
        hits={}
        for n,(tri,_,_) in enumerate(lock.faces()):
            box=bbox(tri)
            for other,name,rect,plane in others:
                if overlaps(box,rect):
                    if intersect(tri,other,plane):hits.setdefault(name,[]).append(n//2)
        assert set(hits)=={"A-hair-back"}
        print(turn,{k:(min(v),max(v)) for k,v in hits.items()})
