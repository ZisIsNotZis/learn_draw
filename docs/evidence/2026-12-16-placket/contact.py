"""Identify the foremost surface at every station of the torso's ink."""
from itertools import groupby
import numpy as np
from source.full import figure, assemble_full
from source.lines import DEPTH_TOLERANCE, Occluders, densify, visible_runs_of_mark


def cover(point, mesh):
    # Cull by projected bounds before solving barycentric depth.
    xy = point[:2]
    mask = ((mesh.low <= xy) & (xy <= mesh.high)).all(axis=1)
    ids = np.flatnonzero(mask)
    a, b, c = mesh.a[ids], mesh.b[ids], mesh.c[ids]
    u, v, w = a-c, b-c, point-c
    def cross(p, q):
        return p[:, 0]*q[:, 1]-p[:, 1]*q[:, 0]
    det = cross(u, v)
    good = abs(det) > 1e-12
    det[~good] = 1
    h, k = cross(w, v)/det, cross(u, w)/det
    depth = c[:, 2]+h*u[:, 2]+k*v[:, 2]
    hit = good & (h >= -1e-9) & (k >= -1e-9) & (h+k <= 1+1e-9)
    ahead = hit & (depth > point[2]+DEPTH_TOLERANCE)
    if ahead.any():
        return mesh.names[ids[np.argmax(np.where(ahead, depth, -np.inf))]]
    return 'ink'


scene = figure.build()
mesh = Occluders(assemble_full.scene_faces(scene))
verts = np.stack([mesh.a, mesh.b, mesh.c])[:, :, :2]
mesh.low, mesh.high = verts.min(axis=0)-1e-6, verts.max(axis=0)+1e-6
for name, owner, kind, source, points in assemble_full.mark_geometry(scene):
    if not name.startswith(('A-bow-', 'A-blouse-', 'A-waist-band')):
        continue
    samples = densify(points)
    labels = [cover(pt, mesh) for pt in samples]
    runs = []
    print(name, len(samples))
    for label, group in groupby(range(len(samples)), key=labels.__getitem__):
        indices = list(group)
        i, j = indices[0], indices[-1]
        if label == 'ink' and j > i:
            runs.append((i, j))
        print(' ', label, len(indices), *(tuple(round(x, 1) for x in samples[t][:2]) for t in (i, j)))
    assert tuple(runs) == visible_runs_of_mark(points, mesh), name
    if name == 'A-blouse-placket':
        # A round cap extends a radius along the concealed continuation.
        # Compare actual hidden samples with the disk at each end of the run.
        radius = figure.LINE_POLICY[kind][1]/2
        for start, stop in runs:
            for end, direction in ((start, -1), (stop, 1)):
                j = end + direction
                while 0 <= j < len(samples):
                    dist = np.linalg.norm(np.subtract(samples[j][:2], samples[end][:2]))
                    if dist >= radius:
                        break
                    if labels[j] != 'ink':
                        x, y, _ = samples[j]
                        print('  cap over', labels[j], 'at', round(x, 2),
                              round(figure.HEIGHT-y, 2), 'inside by', round(radius-dist, 2))
                    j += direction
