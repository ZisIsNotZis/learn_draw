"""Check that the isolated return survives the rest of the figure."""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-long-skirt"))
from areas import area
from source.full import figure as f
from source.lines import densify

root=ET.parse(sys.argv[1])
tones=Counter()
strokes=[]
for e in root.iter():
    if e.get("data-part")=="A-underskirt":
        tones[e.get("fill")]+=area(e.get("d"))
    if e.get("id","").startswith("A-skirt-hem-trim-"):
        strokes.append([tuple(map(float,p.split(","))) for p in e.get("d").split() if "," in p])
print("visible facing before strokes",dict(tones))
assert tones[f.MINT]>0 and tones[f.PALE_BLUE]>0
lip=f.lower_parts()["A-underskirt"].grid[-1]
projected=[(round(x,4),round(f.HEIGHT-y,4)) for x,y,z in densify(lip)]
assert strokes==[projected]
print(len(projected),"unbroken binding samples")
