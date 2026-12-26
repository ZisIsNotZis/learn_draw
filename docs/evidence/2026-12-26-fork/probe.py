"""Follow the two main locks past the sleeve before the pen is applied."""
from pathlib import Path
from unittest.mock import patch
import sys
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-wind'))
from flow import span, names, check

def sections(parts,y):
    def run(keys):
        return span([parts[key] for key in keys], f.HEIGHT-y-.5)
    return run(names[-1:]),run((names[0],names[2])),run(names[1:2])

scene=f.build()
check(scene)
for y in (430,470,520,560,590,620,645,665,690,710,735,750,770,790):
    print(y,*sections(scene['parts'],y))

# Count overlap only when both projected sections are inside the frame.
for turn in range(26,37):
    with patch.dict(f.LAYOUT,turn=turn):
        parts=f.build()['parts']
    gaps={}
    for y in range(655,810):
        a,b,_=sections(parts,y)
        if not a or not b or max(a[0],b[0])>=1024: continue
        gaps[y]=max(a[0],b[0])-min(1024,a[1],b[1])
    print('turn',turn,'gap at 690',round(gaps[690],2),'overlap',
          next((i for i,g in gaps.items() if g<0),None))
