"""Measure projected change of direction at wrist and spread of thumb from index."""
from math import atan2,degrees,dist
from source.full import figure as f

parts=f.build()['parts']
def middle(row):
    return tuple((a+b)/2 for a,b in zip(row[0][:2],row[-1][:2]))
def direction(a,b):
    return degrees(atan2(b[0]-a[0],a[1]-b[1]))

arm=parts['A-arm'].grid
palm=parts['A-hand'].grid
elbow,wrist,arch=map(middle,(arm[2],arm[-1],palm[-1]))
assert arm[-1]==palm[0]
print('wrist',wrist[0],f.HEIGHT-wrist[1])
print('turn',direction(wrist,arch)-direction(elbow,wrist))
print('thumb to index base',dist(middle(parts['A-thumb'].grid[-1]),middle(palm[-1][:2])),
      'to index tip',dist(middle(parts['A-thumb'].grid[-1]),middle(parts['A-finger-1'].grid[-1])))
