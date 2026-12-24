"""Test the elbow interruption with and without the strand on the same turned body."""
from unittest.mock import patch
from source.full import figure as f,assemble_full
from source.lines import Occluders,visible_runs_of_mark
import sys
expected=int(sys.argv[1])
for yaw in range(26,37):
    with patch.dict(f.LAYOUT,turn=yaw):
        scene=f.build()
        world=assemble_full.scene_faces(scene)
        line=next(pts for name,_,_,_,pts in assemble_full.mark_geometry(scene)
                  if name=='A-arm-side-1')
        actual=visible_runs_of_mark(line,Occluders(world))
        clear=visible_runs_of_mark(line,Occluders([face for face in world
                                      if face[2]!='A-hair-underlock']))
        assert len(clear)==1
        assert len(actual)==expected
        print(yaw,len(actual),len(clear))
