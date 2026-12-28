"""Trace visibility of the distant arm and ownership at proposed crossings."""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections, union
for file in sys.argv[1:]:
    print(file)
    for node in ET.parse(file).iter():
        key=node.get('data-part')
        if not key or not node.get('id','').startswith('fill-'):continue
        rows=sections(node.get('d'))
        if key in ('A-far-arm','A-left-cuff','A-hand','A-arm','A-finger-1','A-thumb'):
            print(key, min(rows),max(rows),[(y,[(round(a),round(b)) for a,b in union(rows[y])]) for y in sorted(rows) if y%25==0])
        for x,y in ((665,675),(680,690),(680,720),(622,764),(800,800),(992,352),(928,992),(842,890)):
            if any(a<=x<b for a,b in rows.get(y,())):print(x,y,key)
