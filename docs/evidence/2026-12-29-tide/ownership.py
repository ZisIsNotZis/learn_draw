"""Attribute pale pixel centres to visible SVG fills in the near eye."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections
for path in sys.argv[1:]:
    path=Path(path)
    r,g,b=np.asarray(Image.open(path.parent/'check/draft-fullres.png').convert('RGB'),int)[251:315,716:744].transpose(2,0,1)
    mask=(r>210)&(g>195)&(b>r-11)&(b>g)
    labels=np.full(mask.shape,'edge',object)
    for el in ET.parse(path).iter():
        name=el.get('data-part')
        if not name: continue
        for y,row in sections(el.get('d')).items():
            if not 251<=y<315: continue
            for x0,x1 in row:
                x=np.arange(716,744)+.5
                labels[y-251,(x>=x0)&(x<x1)]=name
    print(path.name,Counter(labels[mask]),Counter(labels[39:][mask[39:]]))
