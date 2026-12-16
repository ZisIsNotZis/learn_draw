"""Check material crossings involving a skirt layer, not just the projected perimeter."""
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-hat"))
from crossings import intersect,bbox,overlaps,depth_plane
from source.full import assemble_full,figure

scene = figure.build()
cloth = figure.lower_parts()
bounds = [(tri,name,bbox(tri),depth_plane(tri),min(p[2] for p in tri),max(p[2] for p in tri))
          for tri,_,name in assemble_full.scene_faces(scene)]
hits = Counter()
for i,(tri,name,box,_,lo,hi) in enumerate(bounds):
    if name not in cloth:
        continue
    for other,owner,rect,plane,l,h in bounds:
        if owner!=name and hi>=l and lo<=h and plane and overlaps(box,rect):
            if intersect(tri,other,plane):
                hits[name,owner]+=1
print("crossings",hits)
assert not hits
