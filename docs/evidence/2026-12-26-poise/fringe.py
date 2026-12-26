"""How much actual eye surface would reappear without foreground hair?"""
from collections import Counter
from source.full import figure as f,assemble_full
from scripts.vector_visibility import visible_fragments,bbox,overlaps

faces=assemble_full.scene_faces(f.build())
for side in ('left','right'):
    groups={k:{f'A-{n}-{side}' for n in keys} for k,keys in (
        ('open',('eye','iris','iris-deep','glint','pupil')),('lash',('lash',)),('brow',('brow',)))}
    watched=set.union(*groups.values())
    rect=bbox([p for t,_,n in faces if n in watched for p in t])
    near=[e for e in faces if overlaps(bbox(e[0]),rect)]
    def areas(drop):
        out=Counter()
        for ring,_,n in visible_fragments([e for e in near if e[2] not in drop]):
            if n in watched:
                out[n]+=abs(sum(x*v-u*y for (x,y,_),(u,v,_) in zip(ring,ring[1:]+ring[:1])))/2
        return [round(sum(out[n] for n in sorted(keys)),2) for keys in groups.values()]
    for label,drop in [('visible',set()),('without bangs',{'A-hair-bangs'}),
                       ('without hair',{n for _,_,n in near if n.startswith('A-hair-')})]:
        print(side,label,*areas(drop),flush=True)
    if side=='right':
        over={n for _,_,n in near if n.startswith('A-hair-brow-')}
        print(side,'without brow locks',*areas(over))
        print(side,'brow locks alone over eye',*areas({n for _,_,n in near if n.startswith('A-hair-')}-over))
        for key in ('A-hair-lock-right','A-hair-temple'):
            print(side,'without',key,*areas({key}))
