"""Signed vault above the chord through the working portion of each lash."""
from source.full import figure as f
from unittest.mock import patch
for strength in (0,.55,1):
    with patch.dict(f.LAYOUT,reserve=strength):
        parts=f.eye_parts()
        for side in ('left','right'):
            path=parts['A-lash-'+side].outline
            a,b=path[4],path[20]
            height=[q.v-a.v-(b.v-a.v)*(q.u-a.u)/(b.u-a.u) for q in path[4:21]]
            print(strength,side,round(min(height),2),round(max(height),2))
