"""Test both joins and the depth order of the lining under chest rotation."""
from pathlib import Path
from math import dist
from unittest.mock import patch
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import bbox, overlaps, intersect, depth_plane
from source.full import figure as f,assemble_full
from scripts.vector_visibility import visible_fragments

for turn in range(26,37):
    with patch.dict(f.LAYOUT,turn=turn):
        scene=f.build()
        band=scene["parts"]["A-right-cuff"]
        lining=scene["parts"]["A-cuff-lining"]
        corners=[band.frame.support().local_to_world(p) for p in band.outline]
        upper,lower=lining.grid
        for p,q in zip(corners,(upper[0],upper[-1],lower[-1],lower[0]),strict=True):
            assert dist(p,q)<1e-9
        box=bbox(upper+lower)
        local=[row for row in assemble_full.scene_faces(scene) if overlaps(box,bbox(row[0]))]
        for tri,_,name in local:
            plane=depth_plane(tri)
            if name==lining.name or not plane:
                continue
            for face,_,_ in lining.faces():
                if overlaps(bbox(face),bbox(tri)):
                    assert not intersect(face,tri,plane),(turn,name)
        def area(hidden):
            return sum(abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(ring,ring[1:]+ring[:1])))/2
                       for ring,_,name in visible_fragments([r for r in local if r[2] not in hidden])
                       if name==lining.name)
        visible=area(())
        bare=area(("A-arm",))
        assert 0<visible<bare
        print(turn,round(visible,1),round(bare,1),flush=True)
