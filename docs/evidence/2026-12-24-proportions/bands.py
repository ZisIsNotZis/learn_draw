"""Read matching runs in a teaching image or an exported plate, outside authoring."""
from PIL import Image
from itertools import groupby
import sys
a=Image.open(sys.argv[1]).convert('RGB')
def runs(y,interval,predicate):
    return [(r[0],r[-1]) for yes,row in groupby(interval,lambda x:predicate(*a.getpixel((x,y))))
            if yes and len(r:=list(row))>=4]
for y in (275,325,345,410,440,460,480,500,520,550,580,600,630,660,700,830):
    print(y,runs(y,range(550,1000),lambda r,g,b:b>110 and b-r>62 and b-g>23),
          runs(y,range(550,980),lambda r,g,b:r>184 and g>195 and b>170 and b<g and g-r<25),
          runs(y,range(550,840),lambda r,g,b:r-g>72 and b-g>16))
def patch(box,select):
    x0,y0,x1,y1=box
    points=[(x,y) for y in range(y0,y1) for x in range(x0,x1)
            if select(*a.getpixel((x,y)))]
    xs,ys=zip(*points)
    return min(xs),min(ys),max(xs),max(ys)
print('tie',patch((600,401,805,560),lambda r,g,b:r-g>85 and b-g>22 and r>148))
print('cheek',patch((660,345,710,399),lambda r,g,b:r>214 and r>g>b and g>202))
print('binding',patch((415,5,570,131),lambda r,g,b:r<100 and g<103 and b<140))
for x in (632,730):
    print(x,patch((x-14,260,x+14,300),lambda r,g,b:g>r+22 and g>b+14))
