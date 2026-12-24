"""Cross-section of the projected material through each twist, before ink."""
from source.full import figure as f,ribbon as r
from math import hypot
scene=f.build()
silk=scene['parts'][r.OWNER]
names=scene['meta']['bow']
g=silk.grid
def merged(segments):
    result=[]
    for lo,hi in sorted(segments):
        if result and lo<=result[-1][1]+1e-6:
            result[-1][1]=max(hi,result[-1][1])
        else:
            result.append([lo,hi])
    return result
for station in ('lift','fall'):
    i=names[station]
    left,right=g[i-r.STEPS][r.HALF_COLS],g[i+r.STEPS][r.HALF_COLS]
    dx,dy=right[0]-left[0],right[1]-left[1]
    length=hypot(dx,dy)
    a,b=[sum(t)/2 for t in zip(g[i][0][:2],g[i][-1][:2])]
    def project(p):
        x,y=p[0]-a,p[1]-b
        return (x*dx+y*dy)/length,(y*dx-x*dy)/length
    stride=2*(len(g[0])-1)
    tris=[list(map(project,t)) for t,_,_ in silk.faces()[(i-r.STEPS)*stride:(i+r.STEPS)*stride]]
    def spans(u):
        segments=[]
        for tri in tris:
            ys=[b+(d-b)*(u-a)/(c-a) for (a,b),(c,d) in zip(tri,tri[1:]+tri[:1]) if min(a,c)<=u<max(a,c)]
            if ys:
                segments.append((min(ys),max(ys)))
        return merged(segments)
    for step in (1,.1):
        half=round(20/step)
        samples=[(sum(b-a for a,b in spans(m*step)),m*step) for m in range(-half,half+1)]
        print(station,step,tuple(round(c,2) for c in min(samples)),max(len(spans(m*step)) for m in range(-half,half+1)))
