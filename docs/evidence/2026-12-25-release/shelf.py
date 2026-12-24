"""Inspect interruptions inside the projected crown before changing strand geometry."""
from itertools import groupby
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-25-screens"))
from spans import slices

root=ET.parse(sys.argv[1]).getroot()
crown=slices(next(n for n in root if n.get('data-part')=='A-hair-bangs'),1)
for y in (175,185,195,205):
    print(y,[(round(a),round(b)) for a,b in crown[y]])
for file in sys.argv[2:]:
    gray=Image.open(file).convert('L')
    for y in (175,185,195,205):
        print(file,y,[(r[0],r[-1],sum(rg)//len(rg)) for value,g in
              groupby(range(650,790),lambda x:gray.getpixel((x,y))//25)
              if len(r:=list(g))>=5 and (rg:=[gray.getpixel((x,y)) for x in r])])
    rgb=Image.open(file).convert('RGB')
    for y,x in ((175,713),(185,718),(195,722),(205,726)):
        print(y,x,[rgb.getpixel((x+dx,y)) for dx in (-10,-2,0,2,10)])
