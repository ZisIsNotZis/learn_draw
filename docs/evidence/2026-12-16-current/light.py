"""Check transmitted field colours inside the branches and the background."""
from source.full import figure as f
from PIL import Image,ImageColor
import sys

scene=f.build()
img=Image.open(sys.argv[1]).convert("RGB")
parts=scene["parts"]
paints={owner:(start,end,stops) for _,_,owners,start,end,stops in scene["washes"]
        for owner in owners}
s=parts["A-hair-streamer"].grid
assert s[-1][:2]==parts["A-hair-loop"].grid[0]
assert s[-1][1:]==parts["A-hair-wisp"].grid[0]


def probe(key,x,y):
    (a,b),(c,d),stops=paints[key]
    t=((x+.5-a)*(c-a)+(y+.5-b)*(d-b))/((c-a)**2+(d-b)**2)
    t=min(1,max(0,t))
    for (u,p),(v,q) in zip(stops,stops[1:]):
        if u<=t<=v:
            expected=[round(i+(j-i)*(t-u)/(v-u))
                      for i,j in zip(ImageColor.getrgb(p),ImageColor.getrgb(q))]
            actual=img.getpixel((x,y))
            print(key,x,y,actual,expected)
            assert max(abs(i-j) for i,j in zip(actual,expected))<=2
            return
    raise AssertionError(key)


for key in ("A-hair-loop","A-hair-wisp","A-hair-streamer"):
    g=parts[key].grid
    for row in ((g[-3],g[-18]) if key.endswith("streamer") else (g[2],g[8])):
        x,y,_=[(a+b)/2 for a,b in zip(row[0],row[-1])]
        probe(key,int(x),int(f.HEIGHT-y))
for x,y in ((300,130),(1000,540)):
    probe("A-local-composition-field",x,y)
for x,y in ((275,490),(275,660)):
    probe("A-field-swell",x,y)
