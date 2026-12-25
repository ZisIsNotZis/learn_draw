"""Follow a colour family across the left foreground, then check its authored owner."""
from itertools import groupby
import sys
import cv2
from source.full import figure

rim = figure.stream_lights()[0]['rim']
for path in ('image.jpg',sys.argv[1]):
    im = cv2.imread(path).astype(int)
    print(path)
    for y in range(880,1024,16):
        b,g,r = im[y,:640].T
        def runs(delta):
            inside = (r-g>delta) & (r>155) & (b>90)
            return [(a[0],a[-1]) for flag,group in groupby(range(640), inside.__getitem__)
                    if flag and len(a:=list(group))>=5]
        edges = sorted(round(x+(u-x)*(y-v)/(w-v),1)
                       for (x,v),(u,w) in zip(rim,rim[1:]+rim[:1])
                       if min(v,w)<=y<max(v,w))
        print(y,runs(35),runs(45),edges if path!='image.jpg' else '')
