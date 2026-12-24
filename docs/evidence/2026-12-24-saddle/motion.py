"""Section the projected union of all lap triangles at quarter-unit intervals."""
from itertools import product
from unittest.mock import patch
import numpy as np
from source.full import figure as f

def edge_height(part, xs):
    # The upper intersection of a triangle and a vertical lies on an edge.
    triangles = np.array([tri for tri, _, _ in part.faces()])
    edges = triangles.reshape(-1, 3)
    ends = np.roll(triangles, -1, axis=1).reshape(-1, 3)
    lo = xs.searchsorted(np.minimum(edges[:, 0], ends[:, 0]))
    hi = xs.searchsorted(np.maximum(edges[:, 0], ends[:, 0]))
    counts = hi - lo
    idx = np.repeat(np.arange(len(edges)), counts)
    col = np.arange(len(idx)) + (lo - counts.cumsum() + counts)[idx]
    x, y, _ = edges[idx].T
    dx, dy, _ = (ends[idx] - edges[idx]).T
    heights = np.full(xs.shape, -np.inf)
    np.maximum.at(heights, col, y + dy * (xs[col] - x) / dx)
    depth = np.full(xs.shape, -np.inf)
    z = edges[idx, 2] + (ends[idx, 2]-edges[idx, 2]) * (xs[col]-x) / dx
    top = y + dy * (xs[col]-x) / dx >= heights[col]-1e-8
    np.maximum.at(depth, col[top], z[top])
    return heights, depth

def inspect_pose(parts, step):
    x = np.arange(390., 551., step)
    heights, depths = map(np.array, zip(*(edge_height(part, x) for part in parts.values())))
    top = heights >= heights.max(axis=0)-1e-8
    owner = np.where(top, depths, -np.inf).argmax(axis=0)
    y = f.HEIGHT - heights.max(axis=0)
    changes = np.flatnonzero(np.diff(owner)) + 1
    names = list(parts)
    runs = [(names[owner[i]], float(x[i])) for i in [0,*changes]]
    lip = names.index("A-underskirt")
    exposed = np.flatnonzero(owner == lip)
    assert [name for name, _ in runs] == ["A-underskirt", "A-fold-cream"]
    crown = exposed[y[exposed].argmin()]
    valley = crown + y[crown:].argmax()
    plateau = exposed[y[exposed] <= y[crown]+.5]
    assert abs(runs[1][1]-x[valley]) <= step
    assert np.all(np.diff(plateau) == 1)
    return np.array([x[crown], y[crown], x[valley], y[valley],
                     y[valley]-y[crown], x[plateau[0]], x[plateau[-1]],
                     x[plateau].mean(), runs[1][1]])

far, knee, hip = f.LAYOUT["lap_supports"]
for dx, dy in product((-12,-6,0,6,12), (-8,0,8)):
    with patch.dict(f.LAYOUT, lap_supports=(far,(knee[0]+dx,knee[1]+dy),hip)):
        parts = f.lower_parts()
        coarse = inspect_pose(parts, .25)
        fine = inspect_pose(parts, .0625)
        assert np.max(np.abs(fine-coarse)) <= .25
        print(dx, dy, *fine.round(3))
