"""At each fingertip compare the authored depth with the nearest other surface."""
from unittest.mock import patch

import numpy as np
from source.full import assemble_full, figure


def margins(scene):
    triangles, names = zip(*((triangle, name) for triangle, _, name
                             in assemble_full.scene_faces(scene)))
    points = np.asarray(triangles)
    a, b, c = points.transpose(1, 0, 2)
    u, v = b-a, c-a
    det = u[:,0]*v[:,1]-u[:,1]*v[:,0]
    for i in range(1,5):
        key = f'A-finger-{i}'
        tip = np.mean(scene['parts'][key].grid[-1], axis=0)
        d = tip-a
        with np.errstate(invalid='ignore', divide='ignore'):
            s = (d[:,0]*v[:,1]-d[:,1]*v[:,0])/det
            t = (d[:,1]*u[:,0]-d[:,0]*u[:,1])/det
            hit = (s>=0)&(t>=0)&(s+t<=1)&(np.asarray(names)!=key)
        depth = a[hit,2]+s[hit]*u[hit,2]+t[hit]*v[hit,2]
        if len(depth):
            j = depth.argmax()
            yield key, np.asarray(names)[hit][j], round(tip[2]-depth[j], 5)
        else:
            yield key, 'clear', None


if __name__ == '__main__':
    for yaw in range(26,37):
        with patch.dict(figure.LAYOUT, turn=yaw):
            print(yaw, *(f'{k} {owner} {gap}' for k,owner,gap in margins(figure.build())))
