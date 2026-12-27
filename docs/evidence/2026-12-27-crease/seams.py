"""Run facing tiling, then apply its parent-plane test to both shaded panels."""
from itertools import product
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-26-facing"))
from tiling import check
from source.full import figure as f

far,knee,(x,y)=f.LAYOUT["lap_supports"]
for dx,dy in product((-8,0,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT["seat_depth"]-dx):
        parts=f.lower_parts()
        for name in ("A-fold-cream","A-skirt-front"):
            panel=parts[name]
            with patch.object(f,"under_sash",lambda faces: faces):
                plain=panel.faces()
            dyed=panel.faces()
            with patch.object(f,"BORDER_BLUE",f.PALE_BLUE):
                count=check(SimpleNamespace(faces=lambda:dyed,material_faces=lambda:plain))
            print(dx,dy,name,len(plain),len(dyed),count)
