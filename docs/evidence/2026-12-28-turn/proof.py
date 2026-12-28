"""Conservation of puff area and clearance of the moving seam."""
from itertools import product
from unittest.mock import patch
from pathlib import Path
import sys
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-facing'))
import clearance

def area(component):
    return sum(abs((b.u-a.u)*(c.v-a.v)-(b.v-a.v)*(c.u-a.u))/2
               for a,b,c in f.triangulate_polygon(component.outline))

for turn,welcome in product((26,31,36),(0,.5,1)):
    with patch.dict(f.LAYOUT,dict(f.respond(welcome),turn=turn)):
        parts=f.build()['parts']
        part=parts['A-right-sleeve']
        puff=part.component()
        light,cool=f.materials(part,puff)
        assert abs(area(light)+area(cool)-area(puff))<1e-7
        assert light.support==cool.support==puff.support
        assert set(zip(cool.outline,cool.outline[1:]))<=set(zip(light.outline[1:],light.outline))
        print(turn,welcome,round(area(cool),2),flush=True)
        assert clearance.test(('A-right-sleeve','A-right-cuff','A-arm','A-hair-underlock'))
