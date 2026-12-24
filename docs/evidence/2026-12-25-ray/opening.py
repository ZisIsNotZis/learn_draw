"""Read the exposed upper wedge before ink and light."""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-25-screens"))
from spans import slices

for node in ET.parse(sys.argv[1]).getroot():
    name = node.get("data-part") or node.get("id")
    if not (node.get("data-part") or name in ("A-rose-stream","A-ice-crest")):
        continue
    rows = slices(node,1)
    for y in (790,800,810,820,830):
        intervals = [(round(a,1),round(b,1)) for a,b in rows[y] if a<300 and b>100]
        if intervals:
            print(y,name,intervals)

# Sample dark intervals in the same window, rejecting thin contour ink.
from itertools import groupby
from PIL import Image
for file in sys.argv[2:]:
    gray = Image.open(file).convert("L")
    for y in range(780,831,5):
        print(file,y,[(row[0],row[-1]) for ok,group in groupby(range(100,300),lambda x:gray.getpixel((x,y))<100)
                      if ok and len(row:=list(group))>=12])
