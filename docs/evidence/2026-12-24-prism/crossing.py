"""Estimate the two-light blend from patches on the same plain skirt."""
from PIL import Image
from statistics import median
import sys
im=Image.open(sys.argv[1]).convert("RGB")
for radius in (1,3):
    def sample(x,y):
        return [median(v) for v in zip(*(im.getpixel((x+i,y+j))
                for i in range(-radius,radius+1) for j in range(-radius,radius+1)))]
    base=sample(812,945)
    rose=sample(836,945)
    green=sample(860,985)
    both=sample(833,985)
    print(radius,"base, rose, green, both",base,rose,green,both)
    print("screen",[round(255-(255-r)*(255-g)/(255-b)) for r,g,b in zip(rose,green,base)])
    print("add",[min(255,r+g-b) for r,g,b in zip(rose,green,base)])
print("warm turn",im.getpixel((350,950)),im.getpixel((482,992)))
