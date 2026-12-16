"""Integrate rear hair, crown and brim only inside the frame."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-long-skirt"))
from areas import area
for svg in sys.argv[1:]:
    sizes = {}
    for p in ET.parse(svg).iter():
        key = p.get("data-part","")
        if key.startswith(("A-hair-","A-hat-","A-face")):
            sizes[key] = sizes.get(key,0)+area(p.get("d"))
    for label,prefix in (("rear",("A-hair-back","A-hair-fall-right","A-hair-underlock")),
                         ("wind",("A-hair-streamer","A-hair-wisp","A-hair-loop")),
                         ("crown","A-hat-crown"),("under","A-hat-brim-under"),("face","A-face")):
        print(label,round(sum(v for n,v in sizes.items() if n.startswith(prefix))))
