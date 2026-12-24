"""Prove a lifted pen keeps its width on both sides of a depth break."""
from math import dist
from source.full import assemble_full as renderer,figure
from source.lines import visible_runs_of_mark,Occluders

scene = figure.build()
for name,owner,cls,points,_ in scene["sheet_marks"]:
    if name not in scene["pressure"]:
        continue
    grid = scene["parts"][owner].grid
    pen = scene["pressure"][name]
    for (left,right),offset in zip(grid,pen):
        width = 2*dist(offset,(0,0))
        assert abs(width-min(figure.LINE_POLICY[cls][1],dist(left[:2],right[:2])/4))<1e-8
    dense = renderer._dense(points)
    offsets = renderer.pressure_samples(points,pen)
    assert len(offsets)==len(dense)
    # A foreground triangle crosses the strand near the bend. Move the
    # same triangle behind it to distinguish depth from a projected cut.
    x,y,z = points[len(points)//2]
    radius = dist(grid[0][0][:2],grid[0][-1][:2])
    def runs(depth):
        tri = tuple((x+u*radius,y+v*radius,z+depth) for u,v in ((-1,-1),(1,-1),(0,1)))
        return visible_runs_of_mark(points,Occluders([(tri,None,"test-cover")]))
    assert runs(-.1)==((0,len(dense)-1),)
    visible = runs(.1)
    assert len(visible)>=2 and visible[0][0]==0 and visible[-1][1]==len(dense)-1
    for lo,hi in visible:
        path = renderer.pen_path(dense[lo:hi+1],offsets[lo:hi+1])
        pts = [tuple(map(float,s.split(","))) for s in path.split() if "," in s]
        assert len(pts)==2*(hi-lo+1)
        for i in (0,hi-lo):
            a,b = pts[i],pts[-1-i]
            assert abs(dist(a,b)-2*dist(offsets[lo+i],(0,0)))<.0002
            assert dist(((a[0]+b[0])/2,figure.HEIGHT-(a[1]+b[1])/2),dense[lo+i][:2])<.0001
    print(name,"visible after crossing",visible)
# The later fringe adds a second pair of tapered locks.
locks = ["A-hair-wisp", "A-hair-loop"]
if "A-hair-brow-fan" in scene["parts"]:
    locks.extend(("A-hair-brow-fan", "A-hair-brow-fine"))
assert set(scene["pressure"]) == {key+"-"+bank for key in locks for bank in ("outer","inner")}
