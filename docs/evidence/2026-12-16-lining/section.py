"""Verify real attachment, invariants of the inner skirt and signed visible sections."""
from source.full import figure as f
from source.lines import densify
from unittest.mock import patch
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-current"))
from profile import nodes,spans

base=f.LAYOUT["lap_supports"]
for i in range(3):
    for dx in (-8,0,8):
        supports=list(base)
        x,y=supports[i]
        supports[i]=(x+dx,y)
        with patch.dict(f.LAYOUT,lap_supports=supports):
            parts=f.lower_parts()
            with patch.object(f,"spread_over_knees",f.settle):
                old=f.lower_parts()
            for key in parts:
                a,b=old[key].grid,parts[key].grid
                if key not in ("A-skirt-front","A-underskirt"):
                    assert a==b
                    continue
                if key=="A-skirt-front":
                    assert a[0]==b[0]
                for u,v in zip(a,b,strict=True):
                    for p,q in zip(u,v,strict=True):
                        assert p[1:]==q[1:] and q[0]<=p[0]
            assert parts["A-skirt-front"].grid[-1]==parts["A-underskirt"].grid[0]

before,after=map(nodes,sys.argv[1:3])
def fixed(paths):
    return [e.attrib for e in paths if not e.get("id").startswith(
            ("fill-A-skirt","fill-A-fold","fill-A-underskirt","A-skirt-"))]
assert fixed(before)==fixed(after)
lip=f.lower_parts()["A-underskirt"].grid[-1]
expected=[(round(x,4),round(f.HEIGHT-y,4)) for x,y,_ in densify(lip)]
visible=[[tuple(map(float,t.split(","))) for t in e.get("d").split() if "," in t]
         for e in after if e.get("id").startswith("A-skirt-hem-trim-")]
assert visible==[expected]
print("one continuous binding",len(expected))

for paths in (before,after):
    for x in (275,320,345,400,450,480,500,550):
        intervals=[]
        for a,b,name in spans(paths,x):
            if not name.startswith("fill-A-underskirt") or not name.endswith(f.PALE_BLUE[1:]):
                continue
            if intervals and abs(a-intervals[-1][1])<.001:
                intervals[-1]=(intervals[-1][0],b)
            else:
                intervals.append((a,b))
        print(x,[(round(a,1),round(b,1)) for a,b in intervals])
