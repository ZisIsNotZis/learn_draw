"""Follow ribbon seams in material order through depth visibility."""
from source.full import figure as f,ribbon as r,assemble_full as a
from source.lines import Occluders,densify,visible_runs_of_mark
from math import dist
import sys
scene=f.build()
cloth=scene['parts'][r.OWNER]
grid=cloth.grid
cuts=scene['meta']['bow']
oc=Occluders(a.scene_faces(scene))
def xy(p):
    return round(p[0]),round(f.HEIGHT-p[1])
for label,i in cuts.items():
    row=grid[i]
    print(label,i,*[xy(p) for p in row[::2]])
for name,k,_,line,_ in scene['sheet_marks']:
    if k==r.OWNER:
        p=densify(line)
        print(name,[(xy(p[i]),xy(p[j])) for i,j in visible_runs_of_mark(line,oc)])
if '--tails' in sys.argv:
    for i in [*range(cuts['root']),*range(cuts['knot'],len(grid)-1)]:
        row=grid[i]
        p,q=row[r.HALF_COLS],grid[i+1][r.HALF_COLS]
        dx,dy=(b-a for a,b in zip(p[:2],q[:2]))
        a,b=row[0],row[-1]
        width=(dx*(b[1]-a[1])-dy*(b[0]-a[0]))/dist(p[:2],q[:2])
        print(i,xy(p),round(width,1),''.join('.' if oc.occluded(*v) else '+' for v in row))
