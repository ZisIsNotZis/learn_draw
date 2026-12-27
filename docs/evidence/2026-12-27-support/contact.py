"""Read native colour runs and independently recover the front SVG owners."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET

import cv2
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections, union

def runs(mask):
    indices = np.flatnonzero(np.diff(np.r_[False, mask, False]))
    return [(a,b) for a,b in indices.reshape(-1,2) if b-a>=2]

def samples(path):
    image = cv2.imread(str(path)).astype(int)
    assert image.shape == (1024,1024,3)
    for y in range(875,916,5):
        b,g,r = image[y].T
        # Separate the greenish glove from rose and mauve accents.
        groups = {'blue':(r<85)&(g<125)&(b<160),
                  'light':(r>160)&(g>=r-3)&(abs(b-r)<35)&(g-r<35),
                  'rose':(r>150)&(g<r-12)&(b>g)}
        print(y,*[f'{key}:{a}-{b}' for key,mask in groups.items()
                  for a,b in runs(mask) if b>810 and a<885])

def owners(path):
    rows = {y:{} for y in (650,690,720,*range(875,916,5))}
    for node in ET.parse(path).iter():
        name = node.get('data-part','')[2:]
        if not name or not node.get('id','').startswith('fill-'):
            continue
        cuts = sections(node.get('d'))
        for y,found in rows.items():
            found.setdefault(name,[]).extend(cuts.get(y,[]))
    for y,found in rows.items():
        lo,hi = (580,740) if y<800 else (810,885)
        print(y,sorted((round(a,1),round(b,1),name) for name,intervals in found.items()
                       for a,b in union(intervals) if a<hi and b>lo))

if __name__ == '__main__':
    plate = Path(sys.argv[1])
    samples('image.jpg')
    samples(plate/'check1/draft-fullres.png')
    owners(plate/'repeat.svg')
