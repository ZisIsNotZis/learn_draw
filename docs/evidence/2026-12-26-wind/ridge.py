"""Does a dark stroke continue under the coral light in both pictures?"""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image

root = Path(sys.argv[1])
p = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
svg = ET.parse(root/p/'artwork.svg')
ridge = svg.find(".//*[@id='A-skirt-ridge-0']")
points = [tuple(map(float,t.split(','))) for t in ridge.get('d').split() if ',' in t]
for path in ('image.jpg',root/'check1/draft-fullres.png'):
    image = Image.open(path).convert('RGB')
    print(path)
    for x in range(270,311,10):
        def rgb(y):
            return image.getpixel((x,y))
        def dip(y):
            return min(sum(rgb(y-3)),sum(rgb(y+3)))-sum(rgb(y))
        y = max(range(830,888),key=dip)
        curve = next(a+(b-a)*(x-u)/(v-u) for (u,a),(v,b) in zip(points,points[1:]) if u<=x<v)
        print(x,y,rgb(y-3),rgb(y),rgb(y+3),dip(y),round(curve,2) if path!='image.jpg' else '')
