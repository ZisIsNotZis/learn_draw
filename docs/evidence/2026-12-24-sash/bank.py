"""Separate background coverage from opaque support at the same projected points."""
from source.full import figure as f,assemble_full
from source.lines import Occluders
import cv2
import numpy as np
scene=f.build()
bank=next(loop for key,loop,_ in scene["field"] if key=="A-field-bank")
outline=np.float32([(p.u,f.HEIGHT-p.v) for p in bank])
mesh=Occluders(assemble_full.scene_faces(scene))
def source(x,y):
    if mesh.occluded(x,f.HEIGHT-y,-1):
        return "surface"
    return "bank" if cv2.pointPolygonTest(outline,(x,y),False)>=0 else "other"
for y in range(650,751,25):
    print(y,*[source(x,y) for x in (780,800,820,840)])
for y in (700,800,900,1000):
    xs=[x for x in range(8,1024,16) if source(x,y)=="bank"]
    print(y,"exposed bank samples",len(xs),xs[:2],xs[-2:])
