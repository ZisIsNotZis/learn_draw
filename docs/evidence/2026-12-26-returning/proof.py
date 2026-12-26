"""Sweep the far elbow through the range used for the sash study."""
from unittest.mock import patch
from itertools import product
import clearance as c

f=c.f
far,knee,(x,y)=f.LAYOUT['lap_supports']
for turn,dx in product((26,31,36),(-8,0,8)):
    with patch.dict(f.LAYOUT,turn=turn,lap_supports=(far,knee,(x+dx,y))):
        print(turn,dx,flush=True)
        assert c.test(('A-left-sleeve','A-left-cuff','A-far-arm','A-bow-ribbon'))
