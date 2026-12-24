"""Find the navy facing between the loose blouse fronts in a review plate."""
from itertools import groupby
from PIL import Image
import sys
a=Image.open(sys.argv[1]).convert("RGB")
def navy(x):
    r,g,b=a.getpixel((x,y))
    return max(r,g)<80 and b>r+15
for y in range(600,686,10):
    print(y,[(span[0],span[-1]) for dark,run in groupby(range(630,680),navy)
             if dark and len(span:=list(run))>3])
