"""Inspect the exported, depth-clipped hem and visible areas before ink."""
from xml.etree import ElementTree as ET
from itertools import groupby
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-long-skirt"))
from areas import visible

for file in sys.argv[1:]:
    print(file)
    areas=visible(file)
    print({key:round(areas[key]) for key in ("A-skirt-front","A-underskirt","A-skirt-teal")})
    for node in ET.parse(file).iter():
        name=node.get("id","")
        if name.startswith("A-skirt-hem-trim-"):
            pts=[tuple(map(float,t.split(","))) for t in node.get("d").split() if "," in t]
            print(name,pts[0],pts[-1],"width",node.get("stroke-width"))
            for back,edges in groupby(zip(pts,pts[1:]),lambda pair:pair[0][0]>pair[1][0]):
                if back:
                    group=list(edges)
                    a,b=group[0][0],group[-1][1]
                    print("return",a,b,round(a[0]-b[0],2))
