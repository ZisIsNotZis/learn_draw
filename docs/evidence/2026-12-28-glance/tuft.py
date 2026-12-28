"""Check each fork against its root and face at all sampled attitudes."""
from itertools import product
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f, ribbon
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import inside,edges,crosses

for welcome in (0.,.5,1.):
    with patch.dict(f.LAYOUT,f.attention(welcome)):
        tie,_,_=ribbon.build(*(f.scale_about_xy(f.LAYOUT['collar_'+side])
                              for side in ('left','right')),
                             f.HEIGHT,f.BOW_MAGENTA,f.BOW_REVERSE,f.BOW_DARK)
        for yaw,roll,nod in product((29,32,35),(-2,1,4),(6,9,12)):
            f.LAYOUT.update(head_turn=yaw,eye_roll=roll,nod=nod)
            skin=f.head_parts(tie.anchors['pin'][0])['A-face'].outline
            eyes=f.eye_parts()
            forks=0
            for key,owner,_,path,_ in eyes['_lash_marks']:
                if not key.startswith('A-lash-tuft-'):
                    continue
                forks+=1
                line=tuple(f.Point(x,y) for x,y,z in path)
                assert line[0] in eyes[owner].outline
                assert all(inside(skin,p) for p in line),(key,welcome,yaw,roll,nod)
                assert not any(crosses(line,e) for e in edges(skin))
            assert forks==4
print('81 poses with four attached tufts')
