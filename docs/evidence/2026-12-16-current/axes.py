"""Compare long directions of actual supports in camera coordinates."""
from source.full import figure as f
import math

parts=f.build()["parts"]


def seat(side):
    sleeve=parts["A-"+side+"-sleeve"]
    x,y,_=sleeve.frame.support().local_to_world(sleeve.anchors["seat"].point)
    return x,f.HEIGHT-y


def angle(a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]
    return round(math.degrees(math.atan2(dy,dx)),1)


left,right=map(seat,("left","right"))
far,near,hip=f.LAYOUT["lap_supports"]
print("hat major axis",f.LAYOUT["hat_roll"])
print("wind tip to low",angle(f.WIND_TIP,f.WIND_LOW))
print("shoulder line",angle(left,right))
print("knee line",angle(far,near))
waist=f.belt(.5,.5)
centre=f.lerp2(left,right,.5)
print("chest from waist, clockwise from vertical",round(90+angle(waist,centre),1))
print("skirt projection at the knees",far,near)
