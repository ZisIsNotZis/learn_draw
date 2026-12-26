"""Compare projected feature inclinations in the native screen frame."""
import math
from source.full import figure as f

parts=f.build()['parts']
def centre(name):
    points=parts['A-'+name].outline
    return tuple((min(a)+max(a))/2 for a in zip(*((p.u,f.HEIGHT-p.v) for p in points)))
def pair(name,a,b):
    print(name,*(tuple(round(x,1) for x in p) for p in (a,b)),
          round(math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])),2))

def seat(side):
    s=parts['A-'+side+'-sleeve']
    x,y,_=s.frame.support().local_to_world(s.anchors['seat'].point)
    return x,f.HEIGHT-y

pair('pupils',centre('pupil-left'),centre('pupil-right'))
pair('stands',*(f.scale_about_xy(f.LAYOUT['collar_'+s])[0] for s in ('left','right')))
pair('shoulders',seat('left'),seat('right'))
pair('belt',f.belt(0,.5),f.belt(1,.5))
pair('knees',*f.LAYOUT['lap_supports'][:2])
pair('chin to belt',f.head_ring()[0],f.belt(.5,.5))
