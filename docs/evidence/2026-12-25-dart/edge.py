"""Find the lit opening between the waist and near arm, without assuming who owns it."""
from itertools import groupby
from PIL import Image
import sys
for path in sys.argv[1:]:
    frame=Image.open(path).convert('RGB')
    print(path)
    for y in range(590,731,10):
        def teal(x):
            r,g,b=frame.getpixel((x,y))
            return g-r>30 and b-r>25 and g>130
        runs=[list(g) for yes,g in groupby(range(710,900),teal) if yes]
        print(y,[(r[0],r[-1]) for r in runs if len(r)>4])
