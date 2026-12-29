"""Visible hair and shoulder spans at the near temple."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union
for file in sys.argv[1:]:
    rows={}
    for el in ET.parse(file).iter():
        if not el.get('id','').startswith('fill-'): continue
        for y,runs in sections(el.get('d')).items():
            if y in (260,300,340,380,405,425,450,490):
                for a,b in union(runs):
                    if b>777 and a<955 and b-a>1:
                        rows.setdefault(y,[]).append((round(a),round(b),el.get('data-part').replace('A-hair-','')))
    for y,row in sorted(rows.items()): print(y,*sorted(row))
