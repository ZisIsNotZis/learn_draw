# SPDX-License-Identifier: AGPL-3.0-or-later
"""Compile a small orthographic study of named, rigid box assemblies to SVG."""
import math
import re
import tempfile
from pathlib import Path

import yaml

from vector_visibility import visible_regions


class AssemblyError(ValueError):
    pass


def fields(value, allowed, required, where):
    if not isinstance(value, dict) or not required <= value.keys() or value.keys() - allowed:
        raise AssemblyError(f"{where}: expected keys {', '.join(sorted(allowed))} "
                            f"(required: {', '.join(sorted(required)) or 'none'})")
    return value


def number(value, where, lo=-10000, hi=10000):
    if type(value) not in (int, float) or not lo <= value <= hi:
        raise AssemblyError(f"{where}: expected a number in [{lo}, {hi}]")
    return float(value)


def vector(value, count, where, lo=-10000, hi=10000):
    if not isinstance(value, list) or len(value) != count:
        raise AssemblyError(f"{where}: expected a list of {count} numbers")
    return tuple(number(v, where, lo, hi) for v in value)


def names(value, where):
    if not isinstance(value, dict) or not value:
        raise AssemblyError(f"{where}: expected a nonempty map of named entries")
    for name in value:
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", name):
            raise AssemblyError(f"{where}: invalid name {name!r} (use letters, digits, _ or -)")
    return value.items()


def color(value, where):
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise AssemblyError(f"{where}: expected a quoted #rrggbb color")
    return value.lower()


def trig(degrees):
    angle = math.radians(degrees)
    return math.cos(angle), math.sin(angle)


def part_transform(where, offset, tip, turn):
    """Tip around local X, turn around Z, translate, then inherit the parent's pose."""
    ct, st = trig(tip)
    cz, sz = trig(turn)
    ox, oy, oz = offset

    def apply(p):
        x, y, z = p
        y, z = y * ct - z * st, y * st + z * ct
        return where((ox + x * cz - y * sz, oy + x * sz + y * cz, oz + z))

    return apply


# Face orientation is local; the small palette gives the simple solids readable planes.
FACES = (((0, 3, 2, 1), .61), ((4, 5, 6, 7), 1.0),
         ((0, 1, 5, 4), .66), ((3, 7, 6, 2), .85),
         ((0, 4, 7, 3), .95), ((1, 2, 6, 5), .73))


def box_faces(size, fill, name, project):
    w, d, h = size
    points = [project((a*w, b*d, c*h)) for c in (0, 1)
              for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
    rgb = tuple(int(fill[i:i+2], 16) for i in (1, 3, 5))
    for (a, b, c, d), tone in FACES:
        ink = "#" + "".join(f"{round(channel * tone):02x}" for channel in rgb)
        for tri in ((a, b, c), (a, c, d)):
            yield tuple(points[i] for i in tri), ink, name


def scene(spec):
    """Validate a study and project its named opaque box faces for the depth solver."""
    required = {"frame", "camera", "parts"}
    spec = fields(spec, required | {"background"}, required, "study")
    width, height = vector(spec["frame"], 2, "frame", 1, 4096)
    if width % 1 or height % 1:
        raise AssemblyError("frame: expected integer pixel dimensions")
    background = color(spec.get("background", "#f2eee5"), "background")
    camera = fields(spec["camera"], {"origin", "scale", "yaw", "pitch"}, {"origin"}, "camera")
    cx, cy = vector(camera["origin"], 2, "camera.origin")
    scale = number(camera.get("scale", 1), "camera.scale", .01, 100)
    ca, sa = trig(number(camera.get("yaw", 25), "camera.yaw", -360, 360))
    cb, sb = trig(number(camera.get("pitch", 28), "camera.pitch", 0, 90))

    def camera_project(p):
        x, y, z = p
        right, forward = x*ca + y*sa, -x*sa + y*ca
        return cx + scale*right, cy + scale*(forward*sb - z*cb), forward*cb + z*sb

    transforms = {}
    faces = []
    boxes = 0
    for name, part in names(spec["parts"], "parts"):
        part = fields(part, {"parent", "at", "tip", "turn", "boxes"}, {"boxes"}, name)
        if "parent" not in part:
            parent = lambda p: p
        else:
            parent_name = part["parent"]
            if not isinstance(parent_name, str) or parent_name not in transforms:
                raise AssemblyError(f"{name}.parent: name an earlier part, got {parent_name!r}")
            parent = transforms[parent_name]
        at = vector(part.get("at", [0, 0, 0]), 3, f"{name}.at")
        tip = number(part.get("tip", 0), f"{name}.tip", -360, 360)
        turn = number(part.get("turn", 0), f"{name}.turn", -360, 360)
        transform = transforms[name] = part_transform(parent, at, tip, turn)
        for label, box in names(part["boxes"], f"{name}.boxes"):
            boxes += 1
            if boxes > 64:
                raise AssemblyError("parts: a small study may use at most 64 boxes")
            tag = f"{name}.{label}"
            box = fields(box, {"at", "size", "fill", "turn"}, {"size", "fill"}, tag)
            size = vector(box["size"], 3, f"{tag}.size", .01, 10000)
            start = vector(box.get("at", [0, 0, 0]), 3, f"{tag}.at")
            fill = color(box["fill"], f"{tag}.fill")
            yaw = number(box.get("turn", 0), f"{tag}.turn", -360, 360)
            box_transform = part_transform(transform, start, 0, yaw)
            faces.extend(box_faces(size, fill, tag,
                                   lambda p: camera_project(box_transform(p))))
    return int(width), int(height), background, faces


def compile_svg(spec, *, id_prefix=""):
    width, height, background, faces = scene(spec)
    rows = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}">', '<!-- background: canvas ground -->',
            f'<rect id="{id_prefix}background" width="{width}" height="{height}" fill="{background}"/>']
    for index, (path, fill, tag) in enumerate(visible_regions(faces)):
        rows.append(f'<!-- {tag}: computed visible face fragments -->')
        rows.append(f'<path id="{id_prefix}face-{index}" data-part="{tag}" fill="{fill}" d="{path}"/>')
    return "\n".join(rows + ["</svg>", ""])


def compile_tip_comparison(spec, part, angles):
    """Show temporary poses at a shared scale, without creating alternate studies."""
    if not 2 <= len(angles) <= 5:
        raise AssemblyError("--compare-tip: supply a part name and 2–5 angles in degrees")
    poses = []
    for raw in angles:
        try:
            value = float(raw)
        except ValueError as exc:
            raise AssemblyError(f"--compare-tip: invalid angle {raw!r}") from exc
        poses.append(number(value, "--compare-tip angle", -360, 360))

    width, height, _, _ = scene(spec)
    parts = spec["parts"]
    if part not in parts:
        raise AssemblyError(f"--compare-tip: unknown part {part!r}; choose from {', '.join(parts)}")
    # Two columns keep the image readable at a normal browser width. A nested SVG clips
    # each tile to the original framing; all tiles use the same camera and scale.
    gutter, label = 12, 30
    cell_width = max(width, 230)
    sheet_w = 2 * cell_width + 3 * gutter
    sheet_h = ((len(poses) + 1) // 2) * (height + label + gutter) + gutter
    scale = min(1, 4096 / max(sheet_w, sheet_h))
    rows = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(sheet_w * scale)}" '
            f'height="{round(sheet_h * scale)}" viewBox="0 0 {sheet_w} {sheet_h}">',
            '<rect width="100%" height="100%" fill="#f5f3ef"/>']
    for i, tip in enumerate(poses):
        y = gutter + (i // 2) * (height + label + gutter)
        x = gutter + (i % 2) * (cell_width + gutter)
        tile = {**spec, "parts": {**parts, part: {**parts[part], "tip": tip}}}
        panel = compile_svg(tile, id_prefix=f"pose-{i}-").removeprefix('<svg ')
        rows.append(f'<text x="{x + 4}" y="{y + 21}" fill="#262522" '
                    f'font-family="sans-serif" font-size="16">{tip:g}°</text>')
        rows.append(f'<svg x="{x}" y="{y + label}" overflow="hidden" {panel.rstrip()}')
    return "\n".join(rows + ["</svg>", ""])


class StudyLoader(yaml.SafeLoader):
    """Safe YAML with one definition per name/key (no forgotten first definition)."""

    def construct_mapping(self, node, deep=False):
        out = super().construct_mapping(node, deep=deep)
        if len(node.value) != len(out):
            raise AssemblyError(f"duplicate mapping key near line {node.start_mark.line + 1}")
        return out


def write_svg(src, out, *, compare_tip=None):
    src, out = Path(src), Path(out)
    if src.suffix.lower() not in {".yaml", ".yml"}:
        raise AssemblyError("study must end in .yaml or .yml")
    if out.suffix.lower() != ".svg":
        raise AssemblyError("output must end in .svg")
    if out.is_symlink():
        raise AssemblyError("output must not be a symbolic link")
    if out.exists() and out.samefile(src):
        raise AssemblyError("output must not point to the study")
    spec = yaml.load(src.read_text(encoding="utf-8"), Loader=StudyLoader)
    svg = (compile_svg(spec) if compare_tip is None
           else compile_tip_comparison(spec, compare_tip[0], compare_tip[1:]))
    # Replace a directory entry, never truncate a linked file or expose a half-written SVG.
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                         dir=out.parent, prefix=".assemble-", delete=False) as file:
            tmp = Path(file.name)
            file.write(svg)
        tmp.replace(out)
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)
