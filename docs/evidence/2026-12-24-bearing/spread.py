"""Ablate only the lateral fan in cufflip, keeping rise and suspension."""
from unittest.mock import patch
from source.full import figure as f

def unspread(point):
    return f.suspended(f.compress(point))

def measure():
    edge=f.lower_parts()['A-skirt-front'].grid[-1]
    x,y,_=max(edge[:len(edge)//2],key=lambda p:p[1])
    print('crest x/y, far end x:',round(x,2),round(f.HEIGHT-y,2),round(edge[0][0],2))
    return x,edge[0][0]

before,left=measure()
with patch.object(f,'spread_over_knees',unspread):
    after,right=measure()
assert before<f.LAYOUT['lap_supports'][1][0]<after and right>left
