"""Probe a dark hairline across a screen light, outside the renderer."""
from PIL import Image
import numpy as np
import sys

for file in sys.argv[1:]:
    rgb=np.array(Image.open(file).convert('RGB'),dtype=int)
    print(file,'column, row, green dip, RGB above / on / below')
    for x in range(840,1001,16):
        # A broad search corridor from the wrist towards the lower corner.
        # Peak contrast may belong to a different edge. Keep all columns.
        y=int(840+(x-825)*.6)
        band=rgb[y-30:y+31,x,1]
        dip=(band[:-6]+band[6:])/2-band[3:-3]
        row=int(dip.argmax())+y-27
        print(x,row,round(max(dip)),*(tuple(map(int,rgb[row+i,x])) for i in (-4,0,4)))
