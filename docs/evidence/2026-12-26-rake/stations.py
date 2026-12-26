"""Read the two shoulder seats and the belt without inferring an invisible spine."""
from math import degrees, atan2
from source.full import figure as f

scene = f.build()
a,b = [scene['parts']['A-'+side+'-sleeve'].frame.origin for side in ('left','right')]
print('shoulders',a.u,f.HEIGHT-a.v,b.u,f.HEIGHT-b.v)
x,y = f.belt(.5,0)
dx,dy = (a.u+b.u)/2-x,y-(f.HEIGHT-(a.v+b.v)/2)
print('upper belt',x,y,'projected offset',dx,dy,'degrees from vertical',degrees(atan2(dx,dy)))
print('belt lower',f.belt(.5,1),'lap seam',f.belt(.5,.58),'wrist',f.arm_chain()[-1])
