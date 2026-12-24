"""Study green pupil centres in a supplied image, separate from the generator."""
import sys
from PIL import Image
from statistics import mean

image = Image.open(sys.argv[1]).convert('RGB')
for margin in (10,15,20):
    centres = []
    for lo,hi in ((600,653),(700,770)):
        points = []
        for y in range(245,305):
            for x in range(lo,hi):
                r,g,b = image.getpixel((x,y))
                if g>r+margin and g>b+margin:
                    points.append((x,y))
        centres.append(tuple(round(mean(c),1) for c in zip(*points)))
        print(margin,lo,len(points),centres[-1])
    print('span',round(centres[1][0]-centres[0][0],1))
