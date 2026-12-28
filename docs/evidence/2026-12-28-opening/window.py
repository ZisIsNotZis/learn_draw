"""Study blue locks and warm openings separately. Thresholds describe colour only."""
from itertools import groupby
import sys
from PIL import Image
def category(rgb):
    r,g,b=rgb
    if b-r>65 and b-g>30 and g-r>28: return 'blue'
    if r>175 and r-g>5 and r-b>4: return 'warm'
    return '-'
for file in sys.argv[1:]:
    im=Image.open(file).convert('RGB')
    print(file)
    for y in (175,200,220,235,245,265,285,305,320,340,360,380,400,420,450,500):
        print(y,' '.join(f'{kind[0]}{xs[0]}-{xs[-1]}' for kind,group in
              groupby(range(510,975),lambda x: category(im.getpixel((x,y))))
              if kind!='-' and len(xs:=list(group))>=5))
