"""Compare visible painted areas and spans of paired features in compiled SVG."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections, union
for file in sys.argv[1:]:
    print(file)
    groups={}
    areas={}
    for node in ET.parse(file).iter():
        name=node.get('data-part','')
        if not node.get('id','').startswith('fill-') or not name.startswith(('A-eye-','A-iris-','A-pupil-','A-glint-')): continue
        # Signed rings subtract interior holes from the visible fill.
        assert node.get("fill-rule")=="nonzero"
        area=0.
        for sub in node.get("d").split("Z"):
            pts=[tuple(map(float,p.split(","))) for p in sub.split() if "," in p]
            area+=sum(x*v-y*u for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]))/2
        areas[name]=areas.get(name,0)+abs(area)
        rows=groups.setdefault(name,{})
        for y,spans in sections(node.get('d')).items():
            rows.setdefault(y,[]).extend(spans)
    for name,rows in sorted(groups.items()):
        spans=[pair for intervals in rows.values() for pair in union(intervals)]
        print(name,round(areas[name]),round(min(a for a,b in spans)),round(max(b for a,b in spans)),min(rows),max(rows))
