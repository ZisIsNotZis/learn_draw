"""Owners through the lower white beside the bridge."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

for path in sys.argv[1:]:
    print(path)
    for node in ET.parse(path).iter():
        name=node.get('data-part','')
        if not name or not node.get('id','').startswith('fill-'):continue
        rows=sections(node.get('d'))
        for y in (275,285,295):
            banks=[(round(a,1),round(b,1)) for a,b in union(rows.get(y,[])) if a<726 and b>700]
            if banks: print(name,y,banks)
