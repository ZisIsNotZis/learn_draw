"""Read actual projected owners across the elbow, independently of ink and light."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from math import ceil
from itertools import groupby

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-screens'))
from spans import slices

for file in sys.argv[1:]:
    rows = {y:['sky']*1024 for y in range(600,751,10)}
    for node in ET.parse(file).getroot():
        name = node.get('data-part') or node.get('id','')
        if not (node.get('data-part') or name.startswith('A-field-')):
            continue
        for y, intervals in slices(node,1).items():
            if y not in rows:
                continue
            for left,right in intervals:
                lo,hi = ceil(left-.5),ceil(right-.5)
                rows[y][lo:hi] = [name.removeprefix('A-')]*(hi-lo)
    print(file)
    for y,row in rows.items():
        print(y,*[(next(xs)[0],key) for key,xs in groupby(enumerate(row[750:930],750),lambda p:p[1])])
    # A visible strip need not read as an attached limb.
    for node in ET.parse(file).getroot():
        part = node.get('data-part')
        if part in ('A-left-sleeve','A-left-cuff','A-far-arm','A-hand'):
            bands = slices(node,1)
            area = sum(b-a for intervals in bands.values() for a,b in intervals)
            print(part,min(bands),max(bands),round(area))
