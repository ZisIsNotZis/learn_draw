"""Inspect the depth winner from the far shoulder through the bow to the lap."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-26-unpin"))
from sections import sections,union

for file in sys.argv[1:]:
    bands={}
    for node in ET.parse(file).iter():
        name=node.get("data-part","")[2:]
        if not name or not node.get("id","").startswith("fill-"):
            continue
        for y,spans in sections(node.get("d")).items():
            if 420<=y<=740:
                for a,b in union(spans):
                    if b>510 and a<710:
                        bands.setdefault(y,[]).append((a,b,name,node.get("fill")))
    for y,row in sorted(bands.items()):
        if y%10==0:
            print(y,*[f'{a:.0f}-{b:.0f}:{name if name!="bow-ribbon" else tone}' for a,b,name,tone in sorted(row)])
