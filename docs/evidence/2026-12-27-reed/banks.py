"""Native blue runs and SVG winning owners at the near shoulder."""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
import cv2
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union
rows=range(260,661,25)
for file in sys.argv[1:]:
    print(file)
    if file.endswith('.svg'):
        table={y:{} for y in rows}
        for node in ET.parse(file).iter():
            k=node.get('data-part','')[2:]
            if not k.startswith(('hair-','right-sleeve','hat-brim-under')) or not node.get('id','').startswith('fill-'): continue
            cuts=sections(node.get('d'))
            for y in rows: table[y].setdefault(k.removeprefix('hair-'),[]).extend(cuts.get(y,[]))
        for y,cells in table.items():
            print(y,*sorted((round(a),round(b),k) for k,v in cells.items()
                            for a,b in union(v) if b>780 and b-a>1))
    else:
        im=cv2.imread(file).astype(int)
        for y in rows:
            b,g,r=im[y].T
            m=(b-g>30)&(b>126)&(r<100)
            print(y,*[f'{i}-{j}' for i,j in np.flatnonzero(np.diff(np.r_[False,m,False])).reshape(-1,2)
                      if j-i>2 and j>780])
