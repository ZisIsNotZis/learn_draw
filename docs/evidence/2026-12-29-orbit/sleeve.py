"""Report visible owners of changed right sleeve intervals."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections
from collections import Counter
def owners(path):
    import numpy as np
    data=np.full((1024,1024),'field',object)
    for el in ET.parse(path).iter():
        if not el.get('id','').startswith('fill-'): continue
        for y,runs in sections(el.get('d')).items():
            if 0<=y<1024:
                for a,b in runs:
                    import math
                    data[y,max(0,math.ceil(a-.5)):max(0,math.ceil(b-.5))]=el.get('data-part')
    return data
a,b=map(owners,sys.argv[1:])
mask=(a!=b)&((a=='A-right-sleeve')|(b=='A-right-sleeve'))
print(Counter(zip(a[mask],b[mask])))
assert all({p,q}=={'A-right-sleeve','A-hair-underlock'} for p,q in zip(a[mask],b[mask]))
