"""Verify the panes, arm and fingers in the compiled depth winners."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

for file in sys.argv[1:]:
    print(file)
    rows={y:{} for y in (274,286,340,590,615,675,690,890)}
    for node in ET.parse(file).iter():
        key=node.get('data-part')
        if not key or not node.get('id','').startswith('fill-'): continue
        spans=sections(node.get('d'))
        for y,owners in rows.items():
            owners.setdefault(key,[]).extend(spans.get(y,[]))
    for y,owners in rows.items():
        print(y,sorted((round(a),round(b),key[2:]) for key,runs in owners.items()
                       for a,b in union(runs) if b>565 and a<955 and (y>500 or key.startswith(("A-eye","A-iris","A-hair-lock","A-pupil")))))
