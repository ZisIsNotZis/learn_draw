"""Compare model grids before occlusion and native sample extent after it."""
from pathlib import Path
import subprocess
import sys
import cv2
import numpy as np

def read(folder):
    base=Path(folder).resolve()
    study=base/'.scratch/35-r1-articulated-study/evidence/A-full-figure-v2'
    code="""from source.full.figure import build
for name,p in sorted(build()['parts'].items()):
    if hasattr(p,'grid'):
        print(name,repr(p.grid))
"""
    lines=subprocess.check_output([sys.executable,'-B','-c',code],cwd=base,
                                  env={'PYTHONPATH':str(study)},text=True)
    return dict(row.split(' ',1) for row in lines.splitlines()),cv2.imread(str(base/'check1/draft-fullres.png'))

a,b=map(read,sys.argv[1:])
assert a[0].keys()==b[0].keys() and 'A-skirt-teal' in a[0]
changed={k for k in a[0] if a[0][k]!=b[0][k]}
assert changed=={'A-hand','A-thumb',*(f'A-finger-{i}' for i in range(1,5))},changed
y,x=np.where(np.any(a[1]!=b[1],axis=2))
print(sorted(changed),len(x),x.min(),x.max(),y.min(),y.max())
