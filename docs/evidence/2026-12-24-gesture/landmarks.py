"""Read projected supporting stations before the garment hides them."""
from source.full import figure as f
from math import atan2,degrees,dist
parts=f.build()['parts']
def mid(row):
    a,b=row[0],row[-1]
    return (a[0]+b[0])/2,f.HEIGHT-(a[1]+b[1])/2
shirt=parts['A-bodice-upper'].grid
arm=parts['A-arm'].grid
for name,grid in [('shirt',shirt),('arm',arm),('hand',parts['A-hand'].grid)]:
    print(name,[(round(x,1),round(y,1)) for x,y in map(mid,grid)])
c=parts['A-right-cuff']
print('cuff',[(round(x),round(f.HEIGHT-y)) for x,y,z in map(c.frame.support().local_to_world,c.outline)])
print('shoulders',[(round(x),round(f.HEIGHT-y)) for x,y,z in (shirt[0][0],shirt[0][-1])])
print('knees, hip',f.LAYOUT['lap_supports'])
for key,a,b in [('torso',shirt[0],shirt[-1]),('upper',arm[0],arm[2]),('forearm',arm[2],arm[-1]),('palm',arm[-1],parts['A-hand'].grid[-1])]:
    x,y=mid(a);u,v=mid(b)
    print(key,round(dist((x,y),(u,v)),1),round(degrees(atan2(u-x,v-y)),1))
