"""Identify strokes that enter the third review window in either new frame."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

for file in sys.argv[1:]:
    strokes=[]
    for node in ET.parse(file).iter():
        if not node.get('data-class'):
            continue
        points=[tuple(map(float,t.split(','))) for t in node.get('d','').split() if ',' in t]
        inside=[(round(x),round(y)) for x,y in points if 288<=x<416 and 896<=y<1024]
        if inside:
            strokes.append((node.get('id'),inside[0],inside[-1]))
    print(Path(file),strokes)
    assert [name for name,_,_ in strokes]==["A-skirt-valley-knee-1"]
