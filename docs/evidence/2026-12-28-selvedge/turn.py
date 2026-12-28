"""Material cuts and projected reversals across collar scales."""
from unittest.mock import patch
from source.full import figure as f, ribbon as r
from source.lines import Occluders,visible_runs_of_mark,densify
from source.parts.frames import face_normal_z
from math import dist

for scale in (.85,1.,1.15):
    with patch.object(f,'TORSO_SCALE',scale):
        scene=f.build()
        tie=scene['parts'][r.OWNER]
        faces=tie.faces()
        mesh=Occluders(faces)
        stride=2*(len(tie.grid[0])-1)
        stations=scene['meta']['bow']
        for a,b in [('tip','root'),('knot','end')]:
            strip=faces[stations[a]*stride:stations[b]*stride]
            signs=[face_normal_z(*tri)>0 for tri,_,_ in strip]
            if b=='end':
                signs.reverse()
            rows=[sum(signs[i:i+stride]) for i in range(0,len(signs),stride)]
            print(scale,a,rows)
            assert not any(rows[:r.STEPS//3])
            assert rows==sorted(rows) and rows[-1]==stride
        for key,owner,_,path,_ in scene['sheet_marks']:
            if owner!=r.OWNER or not ('-cut' in key or '-gather-' in key):
                continue
            runs=visible_runs_of_mark(path,mesh)
            pts=densify(path)
            assert len(runs)==1,key
            print(key,[(round(dist(pts[i],pts[j]),1)) for i,j in runs])
            if key.endswith('-cut'):
                assert runs==((0,len(pts)-1),)
