"""Attached crease routes and simple pen footprints over seated turns."""
from unittest.mock import patch
from itertools import product
from source.full import figure as f, assemble_full as a
from scripts.articulated_construction import triangulate_polygon
from source.lines import Occluders,visible_runs_of_mark
import math

def check(welcome,turn):
    with patch.dict(f.LAYOUT,dict(f.respond(welcome),turn=turn)):
        scene=f.build()
        occluders=Occluders(a.scene_faces(scene))
        seen=[]
        for key,owner,kind,path,ink in scene['sheet_marks']:
            if not key.startswith(('A-lash-flick-','A-lower-rim-','A-bow-gather-',
                                   'A-skirt-valley-','A-skirt-ridge','A-blouse-fall-','A-nose')):
                continue
            if key.startswith('A-blouse-fall-') and not key.endswith('-release'):continue
            if key.endswith('-release'):
                panel=scene['parts'][owner]
                assert path[0] in panel.grid[8] and path[-1] in panel.grid[14]
            if key.startswith('A-lash-flick'):
                assert f.Point(*path[0][:2]) in scene['parts'][owner].outline
            dense=a._dense(path)
            offsets=a.pressure_samples(path,scene['pressure'][key])
            assert len(offsets)==len(dense)
            runs=visible_runs_of_mark(path,occluders)
            if key.endswith('-release'): assert runs,key
            for lo,hi in runs:
                coords=a.pen_path(dense[lo:hi+1],offsets[lo:hi+1])
                poly=tuple(f.Point(*map(float,p.split(','))) for p in coords.split() if ',' in p)
                try: triangulate_polygon(poly)
                except ValueError as exc: raise ValueError((key,lo,hi)) from exc
            if runs: seen.append(key)
        print(welcome,turn,len(seen),flush=True)

for w,t in product((0,.5,1),(26,31,36)):check(w,t)
