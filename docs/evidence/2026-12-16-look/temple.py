"""At the far parting, is skin actually available beneath the hair?"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import f, inside

scene = f.build()["parts"]
for y in (175,185,195,205,215,225,235):
    row = [x for x in range(580,721)
           if inside(scene["A-face"].outline, f.full(x,y))]
    bare = [x for x in row if not inside(scene["A-hair-bangs"].outline,f.full(x,y))]
    print(y, "far boundary", min(row,default=None), "630 in face",630 in row,
          "630 under bangs",inside(scene["A-hair-bangs"].outline,f.full(630,y)),
          "first uncovered by bangs",min(bare,default=None))
