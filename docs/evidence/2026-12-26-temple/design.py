"""Compare constructed landmarks before visibility to distinguish placement from occlusion."""
import json
from source.full import figure as f

parts=f.build()['parts']
output={}
for name in ('face','near-ear','neck','hair-lock-right','mouth',
             'eye-right','iris-right','iris-deep-right','glint-right','pupil-right',
             'eye-left','iris-left','pupil-left','lash-right','brow-right','lash-left'):
    part=parts['A-'+name]
    if hasattr(part,'grid'):
        output[name]=part.grid
    else:
        output[name]=[(q.u,q.v) for q in part.outline]
print(json.dumps(output))
