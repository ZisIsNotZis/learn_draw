"""Locate actual cuff and strand surfaces in both comparison panes."""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union
for path in sys.argv[1:]:
    print(path)
    for node in ET.parse(path).iter():
        name=node.get('data-part','')
        if not (name.startswith(('A-hair-fall-right','A-hair-underlock','A-right-cuff','A-arm')) and node.get('id','').startswith('fill-')):
            continue
        rows=sections(node.get('d'))
        print(name,[(y,[(round(a),round(b)) for a,b in union(rows[y])])
                    for y in (510,550,590,620,655,690,720) if y in rows])
