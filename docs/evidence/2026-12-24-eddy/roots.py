"""Count exposed samples on the straight closure of each spray root."""
from source.full import figure as f,assemble_full
from source.lines import Occluders
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-gaze"))
from containment import inside
from unittest.mock import patch

for dx in (-15,0,15):
    for dy in (-12,0,12):
        far,knee,hip=f.LAYOUT["lap_supports"]
        with patch.dict(f.LAYOUT,lap_supports=(far,(knee[0]+dx,knee[1]+dy),hip)):
            scene=f.build()
            cover=Occluders(assemble_full.scene_faces(scene))
            fields={key:rim for key,rim,_ in f.field()}
            def exposed(q):
                return not inside(fields["A-field-bank"],q) and not cover.occluded(q.u,q.v,-1.)
            counts=[]
            for key in ("A-field-spray","A-field-spur"):
                rim=fields[key]
                a,b=rim[0],rim[-1]
                samples=[f.Point(a.u+(b.u-a.u)*i/100,a.v+(b.v-a.v)*i/100) for i in range(101)]
                counts.append(sum(map(exposed,samples)))
                assert exposed(rim[len(rim)//2])
            if "--tucked" in sys.argv:
                assert counts==[0,0],(dx,dy,counts)
            elif dx==dy==0:
                assert counts[1]>0
            print(dx,dy,*counts)
