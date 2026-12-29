from PIL import Image
from itertools import groupby
import sys
for path in sys.argv[1:]:
 im=Image.open(path)
 for x in (12,45,110,170,300,452,560,810):
  def key(y):
   r,g,b=im.getpixel((x,y))[:3]
   return 'B' if b>g+20 else 'T' if g>r+74 and g<184 else 'G' if g>r+30 else 'P' if r>g+18 else 'S'
  print(x,*[k+str(a[0]) for k,g in groupby(range(300,810),key) if len(a:=list(g))>=5])
