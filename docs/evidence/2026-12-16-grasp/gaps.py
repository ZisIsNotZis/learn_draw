"""Horizontal separation of visible digit fills, before and after their own round ink."""
from math import hypot, sqrt
import sys
from xml.etree import ElementTree as ET


def coordinates(d):
    return [tuple(map(float,s.split(","))) for s in d.split() if "," in s]


def cut(poly,y):
    for (x1,y1),(x2,y2) in zip(poly,poly[1:]+poly[:1]):
        if min(y1,y2)<=y<max(y1,y2):
            yield x1+(x2-x1)*(y-y1)/(y2-y1)


def stroke(points,r,y):
    # A round-capped, round-joined pen is the union of discs and strips.
    for x,v in points:
        if abs(v-y)<=r:
            dx=sqrt(max(0,r*r-(v-y)**2))
            yield x-dx
            yield x+dx
    for (a,b),(c,d) in zip(points,points[1:]):
        length=hypot(c-a,d-b)
        if length and min(b,d)-r<=y<=max(b,d)+r:
            u,v=r*(b-d)/length,r*(c-a)/length
            yield from cut([(a+u,b+v),(c+u,d+v),(c-u,d-v),(a-u,b-v)],y)


def profile(nodes,key):
    shape = [coordinates(s) for e in nodes if e.get("data-part")==key
             for s in e.get("d").split("Z") if s.strip()]
    ink = [(coordinates(e.get("d")),float(e.get("stroke-width"))/2)
           for e in nodes if e.get("id","").startswith(key+"-") and e.get("stroke-width")]
    levels = [v for ring in shape for _,v in ring]
    result = {}
    if levels:
        for step in range(int(4*min(levels)),int(4*max(levels))+1):
            y=step/4
            skin=[x for ring in shape for x in cut(ring,y)]
            if skin:
                both=skin+[x for points,r in ink for x in stroke(points,r,y)]
                result[step]=(min(skin),max(skin),min(both),max(both))
    return result


for filename in sys.argv[1:]:
    nodes=list(ET.parse(filename).iter())
    print(filename)
    rows=[profile(nodes,"A-finger-"+str(i)) for i in range(1,5)]
    for i,(a,b) in enumerate(zip(rows,rows[1:]),1):
        samples=a.keys()&b.keys()
        print(i,"to",i+1,"common height",len(samples)/4)
        for label,j in (("fill",0),("ink",2)):
            gaps=[b[y][j]-a[y][j+1] for y in samples]
            print(label,"max",round(max(gaps,default=0),2),"positive height",sum(x>0 for x in gaps)/4)
