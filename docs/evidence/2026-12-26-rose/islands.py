"""Locate compact bright islands in each eye window without assigning ownership."""
import sys
import cv2

for path in ('image.jpg', sys.argv[1]):
    image = cv2.imread(path)
    print(path)
    for left,right in ((610,664),(697,785)):
        minimum = image[240:310,left:right].min(axis=2)
        for threshold in (235,240,245):
            stats = cv2.connectedComponentsWithStats((minimum>threshold).astype('uint8'))[2]
            print(left,threshold,[(x+left,y+240,w,h,n) for x,y,w,h,n in stats[1:].tolist() if n>=3])
