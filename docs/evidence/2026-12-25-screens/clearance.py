"""Distance from each clipped hand or arm fill to the nearest light boundary."""
import sys
import xml.etree.ElementTree as ET
import cv2
import numpy as np

def rings(node):
    for ring in node.get("d").split("Z"):
        poly=np.array([tuple(map(float,p.split(","))) for p in ring.split() if "," in p],np.float32)
        if len(poly)>2:
            yield poly

def gap(a,b):
    # For disjoint segments the minimum is attained at an endpoint.
    # Check transverse crossings separately, including the closing edges.
    p,q=a[:,None,:],b[None,:,:]
    u,v=np.roll(p,-1,axis=0)-p,np.roll(q,-1,axis=1)-q
    def cross(x,y):
        return x[...,0]*y[...,1]-x[...,1]*y[...,0]
    assert not np.any((cross(u,q-p)*cross(u,q+v-p)<0)&
                      (cross(v,p-q)*cross(v,p+u-q)<0))
    return min(-cv2.pointPolygonTest(y,tuple(map(float,pt)),True)
               for x,y in ((a,b),(b,a)) for pt in x)

paths=list(ET.parse(sys.argv[1]).iter())
rays={node.get("id"):next(rings(node)) for node in paths
      if node.get("style")=="mix-blend-mode:screen"}
assert len(rays)==5
for node in paths:
    if node.get("data-part","").startswith(("A-arm","A-hand","A-thumb","A-finger-")):
        distance,key=min((gap(a,b),name) for a in rings(node) for name,b in rays.items())
        print(node.get("id"),key,round(distance,3))
        assert distance>0
