"""Test projection, eyelid containment, hair and headwear at the study poses."""
from pathlib import Path
from itertools import product
from multiprocessing import Pool
import sys
from unittest.mock import patch
from source.full import figure as f,assemble_full as a
for code in ['25-globe','16-hat','16-gaze']:
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/('2026-12-'+code)))
import exposure as e
from crossings import conflicts
from containment import inside
from source.parts.frames import face_normal_z

def inspect(pose):
    e.yaw,pitch,e.roll=pose
    with patch.dict(f.LAYOUT,head_turn=e.yaw,nod=pitch,eye_roll=e.roll):
        scene=f.build()
        parts=scene['parts']
        faults=[]
        try:faces=a.scene_faces(scene)
        except ValueError as exc:return pose,[str(exc)]
        for side in ('left','right'):
            try:e.inspect(side,parts,faces)
            except AssertionError as exc:faults.append((side,str(exc)))
        for label in ('A-hair-lock-left','A-hair-lock-right','A-hair-ear-loop'):
            if max(face_normal_z(*t) for t,_,_ in parts[label].faces())>=0:faults.append(label)
        face=parts['A-face'].outline
        for label in ('A-brow-shade','A-nose-plane','A-lip-plane','A-mouth','A-lash-left','A-lash-right','A-brow-left','A-brow-right'):
            if not all(p in face or inside(face,p) for p in parts[label].outline):faults.append(label)
        if conflicts(scene):faults.append('hat')
        return pose,faults

if __name__=='__main__':
    assert '--strict' in sys.argv
    with Pool(5) as pool:
        results=pool.map(inspect,product((32,39,42,46,49),(12,18),(-7,-2,5)))
    for pose,faults in results:print('FAIL' if faults else 'ok',pose,faults)
    sys.exit(any(f for _,f in results))
