"""Locate sustained pale, mint and blue runs through the lap."""
from PIL import Image
from itertools import groupby
import sys
for p in sys.argv[1:]:
 im=Image.open(p)
 for y in (600,640,660,680,700,720,740,760,780,800):
  def c(x):
   r,g,b=im.getpixel((x,y))[:3]
   return 'b' if b-r>56 and g-r>50 and b>g and g>135 else 'm' if g-r>45 and g>156 else 'p' if min(r,g,b)>174 else '-'
  print(y,*[k+str(a[0])+'-'+str(a[-1]) for k,v in groupby(range(0,940),c) if len(a:=list(v))>=12 and k!='-'])
