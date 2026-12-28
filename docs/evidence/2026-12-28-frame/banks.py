"""Depth owners of the visible pale intervals around the orbits."""
from xml.etree import ElementTree as et
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union
for file in sys.argv[1:]:
    print(file)
    rows={y:[] for y in (259,270,282,292,305,320,334,345,354)}
    for node in et.parse(file).iter():
        if not node.get('id','').startswith('fill-'):continue
        spans=sections(node.get('d'))
        for y,row in rows.items():
            row.extend((a,b,node.get('data-part')[2:]) for a,b in union(spans.get(y,[]))
                       if b>612 and a<786 and b-a>1)
    for y,row in rows.items():
        print(y,*[f'{a:.0f}-{b:.0f} {k}' for a,b,k in sorted(row)])
