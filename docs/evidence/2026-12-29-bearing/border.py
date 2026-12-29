"""Check depth-winning fill spans at the frame, excluding the field."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union
for node in ET.parse(sys.argv[1]).iter():
    name=node.get('data-part')
    if not name: continue
    rows=sections(node.get('d'))
    for y in (0,1023):
        for a,b in union(rows.get(y,[])):
            if min(1024,b)-max(0,a)>1: print('row',y,name,round(a),round(b))
    for x in (.5,1023.5):
        ys=[y for y,runs in rows.items() if 0<=y<1024 and any(a<=x<=b for a,b in runs)]
        if ys: print('col',x,name,min(ys),max(ys))
