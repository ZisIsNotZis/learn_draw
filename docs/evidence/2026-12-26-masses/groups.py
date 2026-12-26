"""Study continuity at two scales in existing check rasters. No image output."""
import cv2
import sys

def components(mask):
    n,labels,stats,centres=cv2.connectedComponentsWithStats(mask.astype('uint8'),8)
    for i in sorted(range(1,n),key=lambda j:-stats[j,4]):
        x,y,w,h,size=map(int,stats[i])
        if size<1800: break
        yield size,(x,y,x+w-1,y+h-1),tuple(map(round,centres[i]))

for path in ['image.jpg',*sys.argv[1:]]:
    im=cv2.imread(path)
    assert im.shape==(1024,1024,3)
    b,g,r=cv2.split(im.astype('float32'))
    masks={'cream':(r>176)&(g>170)&(b<r+11)&(abs(g-r)<30),
           'dark':(.299*r+.587*g+.114*b)<114,
           'rose':(r-g>65)&(r-b>20)&(g<160)}
    for scale in (2,8):
        print(path,scale)
        for name,mask in masks.items():
            mass=cv2.GaussianBlur(mask.astype('float32'),(0,0),scale)>.5
            print(name,*list(components(mass))[:6])
