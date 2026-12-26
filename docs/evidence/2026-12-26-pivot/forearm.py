"""External study. Compare horizontal runs in the same view, not anatomical diameters."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

im=Image.open('image.jpg').convert('RGB')
rows={}
for n in ET.parse(sys.argv[1]).iter():
    if n.get("data-part")=="A-arm":
        for y,spans in sections(n.get("d")).items():
            rows.setdefault(y,[]).extend(spans)
for y in range(680,831,15):
    def pale(x):
        r,g,b=im.getpixel((x,y))
        return 190<r<240 and 195<g<240 and 180<b<225 and 4<g-b<34
    spans=union([(x,x+1) for x in range(780,950) if pale(x)])
    print(y,[(a,b) for a,b in spans if b-a>5],
          [(round(a),round(b)) for a,b in union(rows[y]) if b-a>5])
