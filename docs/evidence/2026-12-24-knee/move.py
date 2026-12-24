"""Separate a reversed apron triangle from back-facing folded lining."""
from unittest.mock import patch
from source.full import figure as f
from source.parts.frames import face_normal_z
import sys
far,near,hip=f.LAYOUT['lap_supports']
def inspect(dx):
    knee=near[0]+dx,near[1]
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,hip)):
        parts=f.lower_parts()
        panel=parts['A-skirt-front']
        det=min(face_normal_z(*tri) for tri,_,_ in panel.faces())
        edge=panel.grid[-1]
        crown=max(edge[:len(edge)//2],key=lambda p:p[1])
        thread=next(int(n.rsplit("-",1)[1]) for n,*_ in f.lap_marks(parts) if n.startswith("A-skirt-pull-"))
        lift=f.spread_over_knees(f.apron_point(1,f.APRON_KNEE))
        print(dx,round(det,4),round(crown[0],2),thread,round(lift[0]-knee[0],4))
        return det,crown[0],thread,lift[0]-knee[0]
if '--negative' in sys.argv:
    assert inspect(-12)[0]<0
    with patch.object(f,'suspended',lambda p:p):
        assert inspect(-12)[0]>0
else:
    samples=[inspect(dx) for dx in range(-12,13)]
    assert all(det>0 and abs(error)<1e-7 for det,_,_,error in samples)
    print('threads',sorted({s[2] for s in samples}))
    print('reversals',sum(a[1]>b[1] for a,b in zip(samples,samples[1:])))
    assert all(a[1]<b[1] for a,b in zip(samples,samples[1:]))
    if '--fixed' in sys.argv:
        assert len({s[2] for s in samples})==1
