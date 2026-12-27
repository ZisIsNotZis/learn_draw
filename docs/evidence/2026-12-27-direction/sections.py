"""Visible cheek, throat and collar intervals in native SVG coordinates."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

for file in sys.argv[1:]:
    print(file)
    rows={y:{} for y in (340,355,370,385,400,430,455)}
    for node in ET.parse(file).iter():
        key=node.get('data-part')
        if not key or not node.get('id','').startswith('fill-'): continue
        spans=sections(node.get('d'))
        for y,owners in rows.items():
            owners.setdefault(key,[]).extend(spans.get(y,[]))
    for y,owners in rows.items():
        print(y,sorted((round(a),round(b),key[2:]) for key,runs in owners.items()
                       for a,b in union(runs) if b>610 and a<830))
