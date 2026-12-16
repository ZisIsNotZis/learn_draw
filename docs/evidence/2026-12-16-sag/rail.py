"""Identify what covers the free edge and check its handoff to the reverse."""
from source.full import figure, assemble_full
from source.lines import Occluders, visible_runs_of_mark, densify
from math import dist

scene = figure.build()
parts = scene["parts"]
faces = assemble_full.scene_faces(scene)
rim = tuple(row[0] for row in parts["A-fold-cream"].grid)
back = tuple(row[0] for row in parts["A-far-reverse"].grid)
samples = densify(rim)
for omit in ((),('A-skirt-front',),('A-underskirt',),('A-skirt-front','A-underskirt')):
    mesh = Occluders([face for face in faces if face[2] not in omit])
    visible = visible_runs_of_mark(rim,mesh)
    print('removed',omit,[(round(samples[i][0],1),round(samples[j][0],1)) for i,j in visible])
    assert dist(samples[visible[-1][-1]][:2],back[0][:2]) <= figure.LINE_POLICY['free_edge'][1]
    assert visible_runs_of_mark(back,mesh)==((0,len(densify(back))-1),)
