"""Cross expression, tilt, pitch and yaw. Report all failures together."""
from itertools import product
from multiprocessing import Pool
from pathlib import Path
from unittest.mock import patch
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-globe'))
import exposure as e

def check(pose):
    welcome,e.yaw,e.roll,nod=pose
    faults=[]
    f=e.f
    with patch.dict(f.LAYOUT,f.attention(welcome)):
        f.LAYOUT.update(head_turn=e.yaw,eye_roll=e.roll,nod=nod)
        scene=f.build()
        faces=e.assemble_full.scene_faces(scene)
        for side in ('left','right'):
            try:
                e.inspect(side,scene['parts'],faces)
            except AssertionError as exc:
                faults.append((pose,side,str(exc)))
    return faults

if __name__=='__main__':
    assert '--strict' in sys.argv
    poses=list(product((0.,.5,1.),(29,32,35),(-2,1,4),(6,9,12)))
    with Pool(5) as pool:
        failures=[q for batch in pool.map(check,poses) for q in batch]
    for failure in failures:
        print('FAIL',failure)
    print(len(poses),'poses',len(failures),'failures')
    sys.exit(bool(failures))
