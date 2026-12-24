"""Compare projection signs and the material seam over a hip sweep."""
from source.full import figure as f
from source.parts.frames import face_normal_z
from unittest.mock import patch
from itertools import product
from collections import Counter
from pathlib import Path

far,knee,(x,y)=f.LAYOUT['lap_supports']
def read():
    parts=f.lower_parts()
    edge=parts['A-fold-cream'].grid
    assert all(a[0][:2]==b[0][:2] for a,b in zip(edge,parts['A-skirt-teal'].grid))
    assert parts['A-skirt-front'].grid[-1]==parts['A-underskirt'].grid[0]
    return {k:[face_normal_z(*t) for t,_,_ in part.faces()] for k,part in parts.items()},[(round(row[0][0]),round(f.HEIGHT-row[0][1])) for row in edge[:7]]
def sample():
    result={}
    for dx,dy in product((0,-8,8),repeat=2):
        with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
            result[dx,dy]=read()
    return result

base=sample()
print(base[0,0][1])
source=Path(f.__file__).read_text()
assert "t = 1-(1-t)**" not in source
for power in (2,3,4):
    line="    return x,y-.75*t*t*(3-2*t)*rise,z"
    assert source.count(line)==1
    variant=source.replace(line,f"    t = 1-(1-t)**{power}\n"+line)
    exec(compile(variant,f.__file__,'exec'),vars(f))
    new=sample()
    flips=Counter()
    for pose,(parts,edge) in new.items():
        for key,signs in parts.items():
            original=base[pose][0][key]
            assert len(original)==len(signs)
            flips[key]+=sum(a*b<0 or (a!=0 and b==0) for a,b in zip(original,signs))
    print(power,new[0,0][1],+flips)
    if power==2: assert not +flips
