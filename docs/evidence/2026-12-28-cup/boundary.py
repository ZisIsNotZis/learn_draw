"""First column of each sustained colour run. Study only, never render input."""
from PIL import Image
from itertools import groupby
import sys
for path in sys.argv[1:]:
 im=Image.open(path)
 for y in [255,266,275,286,294,300,310,330,350,360,370,380,390,400]:
  def key(x):
   r,g,b=im.getpixel((x,y))[:3]
   return 'K' if max(r,g,b)<110 else 'H' if b>r+42 and b>g+25 else 'W' if g>r+25 else 'P' if r>g+28 else 'S' if r>186 else '-'
  print(y,*[k+str(a[0]) for k,g in groupby(range(555,830),key) if len(a:=list(g))>=3])
