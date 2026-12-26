"""Locate the first sustained train and facing colours below the bank."""
from itertools import groupby
from pathlib import Path
import sys
from PIL import Image

samples = []
for path in [Path("image.jpg"),*(Path(sys.argv[1])/v/"check1/draft-fullres.png"
                                  for v in sys.argv[2:])]:
    image = Image.open(path).convert("RGB")
    print(path)
    for x in range(25,226,25):
        def material(y):
            r,g,b = image.getpixel((x,y))
            if r<85 and 65<g<112 and 85<b<135 and b>r+45:
                return "teal"
            if 175<r<230 and 200<g<240 and 185<b<230 and 0<g-b<28 and g-r<40:
                return "mint"
        first = {}
        for key,group in groupby(range(735,941),material):
            run = list(group)
            if key and len(run)>=5:
                first.setdefault(key,run[0])
        print(x,first)
        if path.name=="image.jpg" and x>=75:
            samples.append((x,first["teal"]))

# Invert the authored surface only for diagnosis. These material
# coordinates never go to a generator or to the isolated builds.
if len(sys.argv)>2:
    sys.path[:0] = [str(Path(sys.argv[1])/sys.argv[2]/".scratch/35-r1-articulated-study/evidence/A-full-figure-v2"),
                    str(Path(sys.argv[1])/sys.argv[2])]
    from source.full import figure as f

    def point(u,v):
        x,y,_ = f.settle(f.on_lap(u,v,.015))
        return x,1024-y

    def station(X,Y):
        # Newton inversion local to the hanging side of the knee.
        u,v = 1.15,.1
        step = .0001
        for _ in range(15):
            x,y = point(u,v)
            if abs(X-x)+abs(Y-y)<1e-7:
                break
            a,b = point(u+step,v)
            c,d = point(u,v+step)
            det = (a-x)*(d-y)-(b-y)*(c-x)
            u += step*((X-x)*(d-y)-(Y-y)*(c-x))/det
            v += step*((Y-y)*(a-x)-(X-x)*(b-y))/det
        assert 1<u<2 and 0<v<1 and abs(X-x)+abs(Y-y)<1e-7
        return u,v

    print("x y  row  across  current width")
    for x,y in samples:
        u,v = station(x,y)
        print(x,y,round(u,3),round(v,3),round(f.far_turn(u),3))
