"""Check the circular-brim assumption on the teacher's lower binding edge."""
import cv2
import numpy as np

b,g,r=cv2.split(cv2.imread("image.jpg").astype(int))
def sample(row):
    # The dark group includes crown and binding. Take its leading
    # edge after the blue hair or underside, before the rose puff.
    mask=(g[row]<86)&(r[row]<95)&(b[row]<132)
    edges=np.flatnonzero(np.diff(np.r_[False,mask,False])).reshape(-1,2)
    return max((int(x) for x,y in edges if x>450 and y-x>22),default=None)

def chord(y):
    # Invert the orthographic projection of a circle at its right edge.
    angle,tilt=np.radians([34,73])
    a,b=361.,361.*np.cos(tilt)
    c,s=np.cos(angle),np.sin(angle)
    h=(a*s)**2+(b*c)**2
    dy=y-251
    return 734+dy*c*s*(a*a-b*b)/h+a*b*np.sqrt(1-dy*dy/h)/np.sqrt(h)

for y in range(100,361,20):
    x=sample(y)
    if x is not None:
        print(y,x,round(chord(y),1),round(x-chord(y),1))

teal=(abs(r-86)<15)&(abs(g-156)<15)&(abs(b-174)<15)
upper=[(sample(y),y) for y in range(100,361,20)]
left=[(int(np.flatnonzero(teal[y,390:570])[0]+390),y) for y in range(40,241,20)]
bottom=[(x,int(np.flatnonzero(teal[410:480,x])[-1]+410)) for x in range(950,1024,8)]
print(left,bottom)
def fit(rows):
    (x,y),(v,u),angle=cv2.fitEllipse(np.float32(rows))
    return np.round([x,y,u/2,angle-90,np.degrees(np.arccos(v/u))],2)
for step in (1,2,3):
    print(step,fit(upper[::step]+left+bottom))

# Test the rightmost extent separately from the sampled rim points.
def extent(model):
    x,y,r,roll,tilt=model
    c,s=np.cos(np.radians(roll)),np.sin(np.radians(roll))
    return x+r*np.hypot(c,s*np.cos(np.radians(tilt)))
print('rightmost x',extent((734,251,361,34,73)),extent(fit(upper+left+bottom)))
for arc in (upper,left,bottom):
    q=np.array(arc)-[734.,251.]
    c,s=np.cos(np.radians(34)),np.sin(np.radians(34))
    u,v=(q@np.array([[c,-s],[s,c]])).T
    expected=np.sign(v)*np.cos(np.radians(73))*np.sqrt(np.maximum(0.,361**2-u*u))
    print('station u/r',np.round(u/361,2),'departure',np.round(v-expected,1))

# Any ellipse has vertical chord centres linear in x and squared
# half-lengths quadratic in x. Pin both roots at the right frame
# and the left tangent x. Solve the remaining conic coefficients.
def constrained(l,top,foot):
    x0=1023
    d=x0-l
    mid=(top+foot)/2
    half=(foot-top)/2
    def coords(rows):
        x,y=np.array(rows).T
        return (x-x0)/d,(y-mid)/d
    u,v=coords(upper+left+bottom)
    # (v-k*u)^2=(1+u)*(h^2+q*u) with h=half/d.
    # Fit the free quadratic first using the measured tangent
    # height, so k is set by the two observed chord centres.
    k=(mid-70)/d
    h2=(half/d)**2
    w=u*(1+u)
    q=w@((v-k*u)**2-(1+u)*h2)/(w@w)
    assert q<0
    print('pinned',l,top,foot,'right tangent',round(x0-d*h2/q,1))
    for label,arc in zip(('upper','left','bottom'),(upper,left,bottom)):
        u,v=coords(arc)
        departure=d*(v-k*u-np.sign(v-k*u)*np.sqrt((1+u)*(h2+q*u)))
        print(label,'vertical departure',np.round(departure,1))
for l,top,foot in [(430,395,462),(428,393,461),(431,397,463)]:
    constrained(l,top,foot)
