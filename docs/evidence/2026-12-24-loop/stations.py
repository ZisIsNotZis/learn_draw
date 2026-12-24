"""Follow material rails through a vertical section of the projected lap."""
from source.full import figure as f

parts=f.build()['parts']
band=parts['A-underskirt'].grid
apron=parts['A-skirt-front'].grid
assert band[0]==apron[-1]
for i,(x,y,z) in enumerate(band[0]):
    if i%2==0:
        print(i,round(x),round(f.HEIGHT-y),round(z,3))
for x in (450,610,650,680,700,750):
    for i in (0,8,14):
        row=band[i]
        hits=[]
        for j,(a,b) in enumerate(zip(row,row[1:])):
            if (a[0]<=x)!=(b[0]<=x):
                t=(x-a[0])/(b[0]-a[0])
                y,z=(a[k]+t*(b[k]-a[k]) for k in (1,2))
                hits.append((round(j+t,1),round(f.HEIGHT-y),round(z,3)))
        print(x,i,hits)

from source.full import assemble_full
from source.lines import Occluders,densify,visible_runs_of_mark
from itertools import product
from unittest.mock import patch
scene=f.build()
oc=Occluders(assemble_full.scene_faces(scene))
for name,_,_,_,rail in assemble_full.mark_geometry(scene):
    if min(v[0] for v in rail)>680 or max(v[0] for v in rail)<680 or min(v[1] for v in rail)>294:
        continue
    points=densify(rail)
    for first,last in visible_runs_of_mark(rail,oc):
        for a,b in zip(points[first:last],points[first+1:last+1]):
            if (a[0]<=680)!=(b[0]<=680):
                y=f.HEIGHT-a[1]-(b[1]-a[1])*(680-a[0])/(b[0]-a[0])
                if y>=730:
                    print(name,round(y,2))

# Is a turn still present anywhere on the rising side when supports move?
far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        pieces=f.lower_parts()
        facing=pieces['A-underskirt'].grid
        assert facing[0]==pieces['A-skirt-front'].grid[-1]
        start=round(f.APRON_LOOP*(len(facing[0])-1))
        def backtrack(row):
            return sum(max(0,a[0]-b[0]) for a,b in zip(row[start:],row[start+1:]))
        print(dx,dy,'backtrack seam, fold, trim',*[round(backtrack(facing[i]),2) for i in (0,8,-1)])
