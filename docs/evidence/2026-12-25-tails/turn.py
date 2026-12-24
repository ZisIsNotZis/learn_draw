"""Compare connected reverse fabric at the turn and the loose fork."""
from PIL import Image
from collections import defaultdict
import sys
for path in sys.argv[1:]:
    im=Image.open(path).convert('RGB')
    seed=(570,640)
    color=im.getpixel(seed)
    assert color[2]>color[1]>color[0] and color[2]-color[0]>40, color
    print(path,color)
    for limit in (30,50,70):
        todo=[seed]
        seen=set(todo)
        rows=defaultdict(list)
        while todo:
            x,y=todo.pop()
            rows[y].append(x)
            for q in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                if q not in seen and 0<=q[0]<im.width and 0<=q[1]<im.height and sum(abs(a-b) for a,b in zip(color,im.getpixel(q)))<=limit:
                    todo.append(q)
                    seen.add(q)
        print(limit,len(seen),min(rows),max(rows),[(y,min(rows[y]),max(rows[y])) for y in range(580,681,10) if y in rows])
