"""Verify the comparison panes against the original images, not the annotation."""
import cv2
import numpy as np
from pathlib import Path
import re
import sys

root = Path(sys.argv[1])
ref = cv2.imread("image.jpg")
art = cv2.imread(str(root/"draft-fullres.png"))
assert ref.shape==art.shape==(1024,1024,3)
count = 0
windows = []
for k,x,y,w,h,zoom in re.findall(r"region-(\d+)\.png.*?at \((\d+),(\d+),(\d+),(\d+)\).*?, ([\d.]+)x",
                                  (root/"report.txt").read_text()):
    pair = cv2.imread(str(root/f"region-{k}.png"))[28:]
    span = len(pair)
    n = int(span/float(zoom))
    left = max(0,min(1024-n,int(x)+(int(w)-n)//2))
    top = max(0,min(1024-n,int(y)+(int(h)-n)//2))
    for pane,source in ((pair[:,:span],ref),(pair[:,-span:],art)):
        original = source[top:top+n,left:left+n]
        assert np.array_equal(pane,original.repeat(span//n,0).repeat(span//n,1))
    windows.append((left,top,n))
    print(k,left,top,n,"both panes verified")
    count = int(k)
assert count==3

# Attribute visible opaque surfaces in the actual enlarged panels.
from collections import Counter
from xml.etree import ElementTree
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-long-skirt"))
from areas import clip
paths = list(ElementTree.parse(sys.argv[2]).iter())
for left,top,n in windows:
    sums = Counter()
    for p in paths:
        name = p.get("data-part")
        if not name:
            continue
        for ring in p.get("d").split("Z"):
            poly = [tuple(map(float,t.split(","))) for t in ring.split() if "," in t]
            for axis,start in enumerate((left,top)):
                poly = clip(clip(poly,axis,start,1),axis,start+n,-1)
            if poly:
                # SVG y points down. Joined loops can contain oppositely wound holes.
                area = sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(poly,poly[1:]+poly[:1]))/2
                sums[name] += -area if "--joined" in sys.argv[3:] else abs(area)
    print((left,top),{k:round(v) for k,v in sums.items() if v>.5})
