"""Independent projected windings, shared seams and local support response."""
from unittest.mock import patch
from source.full import figure
from source.parts.frames import face_normal_z


def check():
    parts = figure.lower_parts()
    bands = [parts[key] for key in ("A-skirt-front", "A-skirt-teal", "A-fold-shadow")]
    for a, b in zip(bands, bands[1:]):
        assert a.grid[-1] == b.grid[0], "open seam"
    for band in bands:
        for tri, _, _ in band.faces():
            assert face_normal_z(*tri) > 0, "reversed or collapsed face"
    hem = bands[-1].grid[-1]
    lip_x, lip_y = figure.stone_lip()[5]
    assert (lip_x, figure.HEIGHT - lip_y) in [pt[:2] for pt in hem]
    return bands[0].grid[0], hem


waist, baseline = check()
for key in ("NEAR_KNEE", "FAR_KNEE"):
    for delta in ((-12, 0), (12, 0), (0, -12), (0, 12)):
        with patch.object(figure, key, figure.offset(getattr(figure, key), *delta)):
            top, hem = check()
            assert top == waist
            # The first and fourth spline stations belong to different knees.
            near, far = 0, (len(hem) - 1) // 2
            assert (hem[near] != baseline[near]) == (key == "NEAR_KNEE")
            assert (hem[far] != baseline[far]) == (key == "FAR_KNEE")
print("base plus eight knee perturbations passed")
