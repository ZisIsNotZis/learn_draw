"""Exact projected areas at and near contact, independent of input order."""
from scripts.vector_visibility import visible_fragments

def face(h,name):
    return [(x,y,h(x)) for x,y in ((0.,0.),(1.,0.),(0.,1.))],None,name

base=face(lambda x:0.,'base')
errors=[]
for case,h,area in [('parallel',lambda x:2e-6,.5),('touch',lambda x:x*.001,.5),
                    ('cross',lambda x:(x-.5)*.001,.125),('tie',lambda x:0.,None)]:
    for reverse in (False,True):
        faces=[base,face(h,'other')]
        if reverse: faces.reverse()
        seen=dict(base=0.,other=0.)
        for poly,_,name in visible_fragments(faces):
            seen[name]+=abs(sum(poly[i-1][0]*p[1]-poly[i-1][1]*p[0] for i,p in enumerate(poly)))/2
        expected=.5*reverse if area is None else area
        if max(abs(seen['other']-expected),abs(seen['base']-(.5-expected)))>1e-9:
            errors.append((case,reverse,seen))
assert not errors,errors
