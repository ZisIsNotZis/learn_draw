"""Open space between visible arm and nearest cuff strand below the cuff."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections
for path in sys.argv[1:]:
    arm,hair={},{}
    for node in ET.parse(path).iter():
        key=node.get('data-part')
        if key not in ('A-arm','A-hair-underlock') or not node.get('id','').startswith('fill-'):
            continue
        rows=arm if key=='A-arm' else hair
        for y,spans in sections(node.get('d')).items():
            rows.setdefault(y,[]).extend(spans)
    gaps=[(min(a for a,b in hair[y])-max(b for a,b in arm[y]),y) for y in range(660,721)]
    print(path,min(gaps),sum(g<3 for g,y in gaps),[(y,round(g,1)) for g,y in gaps[::10]])
