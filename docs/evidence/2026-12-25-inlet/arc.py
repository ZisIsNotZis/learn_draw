"""Distinguish a return crossing the skirt from the small patch by the wrist."""
import sys
from pathlib import Path
import xml.etree.ElementTree as ET
import cv2
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-screens'))
from spans import slices

rgb=cv2.imread('image.jpg')[830:,760:960,::-1].astype(int)
for tol in (15,25,35):
    mask=(abs(rgb-[183,127,156])<=tol).all(2)
    _,_,stats,_=cv2.connectedComponentsWithStats(mask.astype('uint8'),connectivity=8)
    print(tol, [tuple(map(int,(x+760,y+830,w,h,a))) for x,y,w,h,a in stats[1:] if a>25])
for path in sys.argv[1:]:
    print(path)
    for node in ET.parse(path).getroot():
        if node.get('id') in ('A-rose-return','A-mint-stream'):
            rows=slices(node,1)
            print(node.get('id'), min(rows),max(rows))
            for y in (900,920,940,960,980,1000):
                print(y,[(round(a),round(b)) for a,b in rows[y]])
