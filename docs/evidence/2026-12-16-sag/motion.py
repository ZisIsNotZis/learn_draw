"""Check shared suspension under translations of the individual knee and hip supports."""
from pathlib import Path
from unittest.mock import patch
import runpy
from source.full import figure as f

verify = runpy.run_path(str(Path(__file__).resolve().parent.parent/'2026-12-16-turnback/proof.py'))['verify']
base = f.LAYOUT['lap_supports']
for i,(x,y) in enumerate(base):
    for dx in (-8,0,8):
        moved = list(base)
        moved[i] = (x+dx,y)
        with patch.dict(f.LAYOUT,lap_supports=moved):
            parts = f.lower_parts()
            verify(parts)
            with patch.object(f,'suspended',lambda p:p):
                baseline = f.lower_parts()
            for key,part in parts.items():
                for row,raw in zip(part.grid,baseline[key].grid,strict=True):
                    for point,old in zip(row,raw,strict=True):
                        assert point==f.suspended(old),key
            for key in ('A-skirt-teal','A-fold-cream','A-skirt-front'):
                assert parts[key].grid[0]==baseline[key].grid[0]
            far,near,_ = moved
            mid = f.lerp2(far,near,.5)
            displacement = f.HEIGHT-mid[1]-f.suspended((mid[0],f.HEIGHT-mid[1],0))[1]
            print(i,dx,round(displacement,2))
