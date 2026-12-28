"""Native stations and projected free lengths in collar and skull space."""
from source.full import figure as f, ribbon
from unittest.mock import patch
from math import dist
def centre(row):
    u,v=f.lerp2(row[0],row[-1],.5)
    return u,f.HEIGHT-v
def measure(label,rows):
    points=list(map(centre,rows))
    print(label,*(round(q,1) for q in points[-1]),round(sum(map(dist,points,points[1:])),1))
for angle in (0,15,30):
    with patch.object(f,'UPDRAFT',angle):
        s=f.build()['parts']
        print(angle)
        bow=s[ribbon.OWNER].grid
        names=[k for k,_ in ribbon.sections()]
        measure('long tail',bow[names.index('root')*ribbon.STEPS::-1])
        measure('short tail',bow[names.index('knot')*ribbon.STEPS:])
        for key in ('streamer','loop','wisp'):
            measure(key,s['A-hair-'+key].grid)
        x,y,_=s["A-waist-wing"].grid[8][0]
        print("far wing",round(x,1),round(f.HEIGHT-y,1))
        x,y,_=s["A-hat-brim-under"].grid[-1][0]
        print("brim tip",round(x,1),round(f.HEIGHT-y,1))
