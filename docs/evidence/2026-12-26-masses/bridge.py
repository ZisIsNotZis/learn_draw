"""Identify graphic connections that persist through changes of viewing scale."""
import numpy as np
import cv2
import sys

def joins(image,points):
    _,lab=cv2.connectedComponents(image.astype('uint8'),connectivity=8)
    keys=[]
    for x,y in points:
        a=lab[y-4:y+5,x-4:x+5]
        keys.append(int(np.bincount(a.ravel()).argmax()))
    return '-' if 0 in keys else '+' if len(set(keys))==1 else '/'

for path in ['image.jpg',*sys.argv[1:]]:
    im=cv2.imread(path)
    assert im.shape==(1024,1024,3)
    b,g,r=cv2.split(im.astype('float32'))
    print(path)
    for scale in (2,4,8,12,16):
        def view(m):
            return cv2.GaussianBlur(m.astype('float32'),(0,0),scale)>.5
        mid=view((r>176)&(g>170)&(b<r+11)&(abs(g-r)<30))
        pools=[view((.299*r+.587*g+.114*b)<th) for th in (96,108,120,132,144)]
        print(scale,*(joins(mid,points) for points in
            [[(736,601),(660,818)],[(736,601),(850,740)],[(736,601),(985,510)]]),
            *(''.join(joins(d,points) for d in pools) for points in
            [[(432,881),(620,982)],[(620,982),(805,947)],[(725,160),(761,66)]]))
