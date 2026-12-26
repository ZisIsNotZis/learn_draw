"""Trace the light between the rim and the rear body across eleven turns."""
from pathlib import Path
from unittest.mock import patch
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-wind'))
from flow import f,check,names,rear,span

def inspect(scene):
    parts = scene["parts"]
    check(scene)
    strand = parts[rear+'-rim']
    bank = parts[rear]
    # Both sheets share a depth after the parting. A transverse
    # test cannot catch coplanar overlap. Linear edges can only
    # change their horizontal ordering between vertex heights
    # if the signed gap becomes negative at an interval end.
    heights = sorted({p[1] for part in (strand,bank)
                      for row in part.grid[16:] for p in row})
    def gap(y):
        a,b = span([strand],y),span([bank],y)
        if a and b:
            return a[0]-b[1]
    values = [g for y in heights for eps in (-1e-7,1e-7)
              if (g:=gap(y+eps)) is not None]
    assert min(values)>-1e-6,min(values)
    def report(row):
        y = f.HEIGHT-row-.5
        a = span([strand],y)
        if not a or a[0]>=f.WIDTH:
            return '-'
        return round(gap(y),2)
    return tuple(report(y) for y in (610,620,630,640,650,660))

if __name__ == "__main__":
    root = Path(sys.argv[1])
    module = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/source/full/figure.py')
    base = {}
    for v in ('drawknee','freerim','liftrim','earlyrim'):
        path = root/v/module
        exec(compile(path.read_text(),str(path),'exec'),vars(f))
        for yaw in range(26,37):
            with patch.dict(f.LAYOUT,turn=yaw):
                scene = f.build()
                parts = scene['parts']
                if v=='drawknee':
                    base[yaw] = {k:parts[k].grid for k in names}
                for k in names:
                    stop = (18 if v=='earlyrim' else 19) if k==rear+'-rim' else None
                    assert parts[k].grid[:stop]==base[yaw][k][:stop]
                print(v,yaw,*inspect(scene),flush=True)
        if v=='drawknee':
            continue
        for turn in (.70,.86,.98):
            for length in (2.2,2.6,3.0):
                if (turn,length)==(.86,2.6):
                    continue
                source = path.read_text()
                assert source.count('angle*.86')==source.count('reach = 2.6*radius')==1
                changed = source.replace('angle*.86',f'angle*{turn}').replace(
                    'reach = 2.6*radius',f'reach = {length}*radius')
                exec(compile(changed,str(path),'exec'),vars(f))
                print(v,turn,length,*inspect(f.build()),flush=True)
