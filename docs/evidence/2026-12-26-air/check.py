"""Keep the two causes separate and check the rear rim through the chest turns."""
from pathlib import Path
from unittest.mock import patch
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-stream'))
from parting import f,inspect,names,rear,span
from scripts.articulated_construction import triangulate_polygon

root = Path(sys.argv[1])
module = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/source/full/figure.py')
fields,locks = {},{}
for v in ('liftrim','broadbank','windward','openair'):
    path = root/v/module
    src = path.read_text()
    exec(compile(src,str(path),'exec'),vars(f))
    fields[v] = f.field()
    swell = fields[v][0][1]
    assert len(triangulate_polygon(swell))==len(swell)-2
    assert fields[v][1:]==fields['liftrim'][1:]
    if v=='windward':
        assert fields[v]==fields['liftrim']
    if v=='openair':
        assert fields[v]==fields['broadbank']
    for yaw in range(26,37):
        with patch.dict(f.LAYOUT,turn=yaw):
            scene = f.build()
            grids = {k:scene['parts'][k].grid for k in names}
            locks[v,yaw] = grids
            if v in ('broadbank','openair'):
                control = 'liftrim' if v=='broadbank' else 'windward'
                assert grids==locks[control,yaw]
            for k in names:
                stop = 14 if k.startswith(rear) else None
                assert grids[k][:stop]==locks['liftrim',yaw][k][:stop]
            print(v,yaw,*inspect(scene),flush=True)
    if v=='openair':
        for drift,turn in product((.32,.47,.62),(.5,.68,.8)):
            if (drift,turn)==(.47,.68):
                continue
            assert src.count('.47*radius*gust')==src.count('1-.68*math.sin(math.pi*phase)')==1
            changed = src.replace('.47*radius*gust',f'{drift}*radius*gust').replace(
                '1-.68*math.sin(math.pi*phase)',f'1-{turn}*math.sin(math.pi*phase)')
            exec(compile(changed,str(path),'exec'),vars(f))
            scene = f.build()
            limits = span([scene['parts'][rear+s] for s in ('','-shade')],f.HEIGHT-640.5)
            print('wind',drift,turn,*map(lambda x:round(x,1),limits),*inspect(scene),flush=True)
