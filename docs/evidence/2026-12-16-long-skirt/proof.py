"""Perturb each support independently and verify that cloth follows it."""
from unittest.mock import patch
from source.full import figure as f
from source.parts.frames import face_normal_z

original = f.LAYOUT["lap_supports"]
for index in range(3):
    for shift in (-8, 0, 8):
        contacts = list(original)
        x, y = contacts[index]
        contacts[index] = x, y + shift
        with patch.dict(f.LAYOUT, lap_supports=contacts):
            parts = f.lower_parts()
            for part in parts.values():
                assert all(face_normal_z(*points) > 0 for points, _, _ in part.faces()), part.name
            far, near, hip = contacts
            for x, y in contacts:
                v = (x - far[0]) / (hip[0] - far[0])
                px, py, _ = f.lap_point(1, v)
                assert abs(px-x) < 1e-7 and abs(py-(f.HEIGHT-y)) < 1e-7
            assert f.lap_marks(parts)[0][3] == parts['A-skirt-front'].grid[-1]
print("upright patches, three contacts and binding verified")
