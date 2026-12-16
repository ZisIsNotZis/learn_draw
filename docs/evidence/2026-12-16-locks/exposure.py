"""Report only named body parts gained when the side locks are removed."""
from collections import defaultdict
from scripts.vector_visibility import visible_fragments
from source.full import figure, assemble_full

regions = {
    "face": ("A-face", "A-eye-", "A-lash-", "A-iris-", "A-pupil-", "A-glint-"),
    "neck": ("A-neck", "A-visible-neck-skin"),
    "collar": ("A-collar-",),
    "left sleeve": ("A-left-sleeve", "A-left-cuff"),
    "right sleeve": ("A-right-sleeve", "A-right-cuff"),
    "far arm": ("A-far-arm",),
    "near arm": ("A-arm",),
    "hand": ("A-hand", "A-thumb", "A-finger-"),
}


def totals(faces):
    visible = defaultdict(float)
    for ring, _, name in visible_fragments(faces):
        for label, prefixes in regions.items():
            if name.startswith(prefixes):
                visible[label] += abs(sum(p[0]*q[1]-q[0]*p[1]
                                          for p,q in zip(ring,ring[1:]+ring[:1])))/2
    return visible


if __name__ == "__main__":
    faces = assemble_full.scene_faces(figure.build())
    # These parts are entirely inside the frame. Retain all competing occluders.
    def side(name):
        return name.startswith("A-hair-") and name not in {"A-hair-back", "A-hair-bangs"}
    actual = totals(faces)
    clear = totals([face for face in faces if not side(face[2])])
    print("group / visible / gained without side hair")
    for label in regions:
        print(label, round(actual[label]), round(clear[label]-actual[label]))
