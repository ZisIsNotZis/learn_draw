"""Measure the blue return separately from its dark rim on the exported garment."""
import sys
from pathlib import Path
from source.full import figure as f
from source.lines import densify
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'2026-12-16-current'))
from profile import nodes,spans

paths = nodes(sys.argv[1])
lip = f.lower_parts()['A-underskirt'].grid[-1]
expected = [(round(x,4),round(f.HEIGHT-y,4)) for x,y,z in densify(lip)]
visible = [[tuple(map(float,t.split(','))) for t in e.get('d').split() if ',' in t]
           for e in paths if e.get('id','').startswith('A-skirt-hem-trim-')]
print('rim',len(expected),[len(r) for r in visible])
assert visible==[expected]
layers = set(f.lower_parts())
garment = [e for e in paths if e.get('data-part') in layers]
for x in (320,345,400,450,480,500):
    runs = []
    for a,b,name in spans(garment,x):
        if name=='fill-A-underskirt-tone-'+f.PALE_BLUE[1:]:
            if runs and abs(runs[-1][1]-a)<.001:
                a = runs.pop()[0]
            runs.append((a,b))
    print(x,[(round(a,1),round(b,1)) for a,b in runs if b-a>.01])
