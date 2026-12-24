"""Locate isolated dark marks before comparing expression. Coordinates are image indices."""
from PIL import Image
import sys
im=Image.open(sys.argv[1]).convert("L")
for limit in (135,170,195,210):
    def components(box):
        x0,y0,x1,y1=box
        dark={(x,y) for x in range(x0,x1) for y in range(y0,y1) if im.getpixel((x,y))<limit}
        while dark:
            blob={dark.pop()}
            queue=list(blob)
            while queue:
                x,y=queue.pop()
                for u in range(x-1,x+2):
                    for v in range(y-1,y+2):
                        if (u,v) in dark:
                            dark.remove((u,v))
                            blob.add((u,v))
                            queue.append((u,v))
            if len(blob)>1 and all(x0<x<x1-1 and y0<y<y1-1 for x,y in blob):
                yield blob
    marks=[]
    for box in ((650,308,680,338),(670,341,700,368)):
        blob=max(components(box),key=len,default=None)
        if not blob:
            marks.append(None)
            continue
        x,y=zip(*blob)
        marks.append(((min(x),min(y),max(x),max(y)),len(blob)))
    print(limit,marks)
