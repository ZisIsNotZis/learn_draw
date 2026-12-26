"""Render the full figure: parts -> supports -> scene faces -> visible regions -> SVG.

The renderer is the project's own: `scripts/vector_visibility` decides which triangle
of which part is visible from the depth of each triangle, and every authored mark is
clipped by the same depth test.  Nothing here decides a visible cut.
"""
from __future__ import annotations

import html
import re

from scripts.articulated_construction import component_faces, triangulate_polygon
from scripts.vector_visibility import visible_regions

from ..lines import Occluders, visible_runs_of_mark
from . import figure
from .boundary import outline


def scene_faces(scene):
    planar = []
    for part in scene["parts"].values():
        if not hasattr(part, "component"):
            continue
        component = part.component()
        try:
            triangulate_polygon(component.outline)
        except ValueError as exc:
            raise ValueError(f"{component.name}: {exc}") from exc
        planar.append(component)
    faces = list(component_faces(planar, figure.CAMERA))
    for part in scene["parts"].values():
        if hasattr(part, "faces") and not hasattr(part, "component"):
            faces.extend(part.faces())
    return tuple(faces)


def mark_geometry(scene):
    marks = []
    for part in scene["parts"].values():
        if not hasattr(part, "component"):
            continue
        support = part.frame.support()
        for index, edge in enumerate(part.edges):
            if edge.type not in figure.LINE_POLICY:
                continue
            points = tuple(support.local_to_world(p) for p in edge.points)
            marks.append((f"{part.name}-{edge.type}-{index}", part.name, edge.type,
                          f"{part.name}.edges[{index}] ({edge.intent})", points))
    for name, owner, line_class, points, _ink in scene["sheet_marks"]:
        if line_class not in figure.LINE_POLICY:
            raise ValueError(f"{name}: undeclared line class {line_class}")
        if owner not in scene["parts"]:
            raise ValueError(f"{name}: owner {owner} is not a declared part")
        marks.append((name, owner, line_class, f"{name} sampled on its sheet surface", points))
    return tuple(marks)


def _flip(path):
    """Backend paths are plane coordinates with y up; SVG is y down.  Flip the y once."""
    tokens = re.findall(r"[MLZ]|[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?", path)
    out, index, expect_y = [], 0, False
    while index < len(tokens):
        token = tokens[index]
        if token in ("M", "L", "Z"):
            out.append(token)
            index += 1
            expect_y = token != "Z"
            continue
        x = float(token)
        y = float(tokens[index + 1]) if index + 1 < len(tokens) else 0.0
        out.append(f"{x:.12g},{figure.HEIGHT - y:.12g}")
        index += 2
    return " ".join(f"{float(a):.4f},{float(b):.4f}" if "," in q else q
                    for q in outline(" ".join(out)).split()
                    for a,b in [q.split(",") if "," in q else ("","")])


def _dense(points):
    from ..lines import densify
    return densify(points)


def pressure_samples(points, offsets):
    """Carry half-width vectors on the same samples used for depth clipping."""
    if len(points) != len(offsets):
        raise ValueError("one pen offset per mark station required")
    result = []
    for i, (a,b) in enumerate(zip(points,points[1:])):
        steps = len(_dense((a,b)))-1
        for j in range(steps):
            result.append(tuple(x+(y-x)*j/steps for x,y in zip(offsets[i],offsets[i+1])))
    return result+[offsets[-1]]


def pen_path(segment, offsets):
    """Join the two edges of the pen only across this visible interval."""
    banks = []
    for sign in (1,-1):
        banks.append([f"{x+sign*u:.4f},{figure.HEIGHT-y-sign*v:.4f}"
                      for (x,y,_),(u,v) in zip(segment,offsets)])
    return "M "+" L ".join(banks[0]+banks[1][::-1])+" Z"


def render_svg(scene):
    faces = scene_faces(scene)
    regions = tuple(visible_regions(faces))
    occluders = Occluders(faces)
    parts = scene["parts"]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{figure.WIDTH}" '
        f'height="{figure.HEIGHT}" viewBox="0 0 {figure.WIDTH} {figure.HEIGHT}">',
        '<title>Full figure — the girl seated, built from parts; no image read</title>',
        '<desc>One connected object per part, each traceable to the study that authored it. '
        'Depth decides visibility; no visible cut is authored.</desc>',
    ]
    paints = {}
    for key,intent,owners,(a,b),(c,d),stops in scene.get("washes",()):
        out.append(f'<!-- wash-{key}: {html.escape(intent)} -->')
        out.append(f'<defs><linearGradient id="wash-{key}" gradientUnits="userSpaceOnUse" '
                   f'x1="{a}" y1="{b}" x2="{c}" y2="{d}">')
        for pos,tone in stops:
            out.append(f'<stop offset="{pos}" stop-color="{tone}"/>')
        out.append('</linearGradient></defs>')
        for owner in owners:
            if owner in paints:
                raise ValueError(f"two washes for {owner}")
            paints[owner] = f"url(#wash-{key})"
    sky = paints.get("A-local-composition-field",figure.BACKGROUND_SKY)
    out.append('<!-- A-local-composition-field: sky behind the swell -->')
    out.append(f'<rect id="A-local-composition-field" x="0" y="0" width="{figure.WIDTH}" '
               f'height="{figure.HEIGHT}" fill="{sky}"/>')
    for name, points, color in scene.get("field", ()):
        d = "M " + " L ".join(f"{p.u:.2f},{figure.HEIGHT - p.v:.2f}" for p in points) + " Z"
        out.append(f'<!-- {html.escape(name)}: the picture field, painted behind every part -->')
        out.append(f'<path id="{html.escape(name)}" d="{d}" fill="{paints.get(name,color)}"/>')
    # Each tone has its own path. Keep a common data-part across both faces.
    from collections import Counter
    tones = Counter(name for _, _, name in regions)
    fills = {}
    for path, color, name in regions:
        region = name if tones[name] == 1 else name + "-tone-" + color.lstrip("#")
        fills.setdefault(name, []).append("fill-" + html.escape(region))
        intent = parts[name].intent if name in parts else ""
        out.append(f'<!-- {html.escape(name)}: {html.escape(intent)} -->')
        out.append(f'<path id="fill-{html.escape(region)}" data-part="{html.escape(name)}" '
                   f'd="{_flip(path)}" fill="{paints.get(name,color)}" fill-rule="nonzero"/>')
    clipped = drawn = 0
    # Width follows line class. Sheet marks carry their material ink.
    sheet_ink = {name: ink for name, _, _, _, ink in scene["sheet_marks"]}
    if len(sheet_ink) != len(scene["sheet_marks"]):
        raise ValueError("duplicate sheet mark name")
    for name, owner, line_class, source, points in mark_geometry(scene):
        runs = visible_runs_of_mark(points, occluders)
        if not runs:
            continue
        color, width = figure.LINE_POLICY[line_class]
        color = sheet_ink.get(name, color)
        out.append(f'<!-- {html.escape(name)}: class={line_class} owner={html.escape(owner)} '
                   f'source={html.escape(source)} depth-clipped -->')
        dense = _dense(points)
        offsets = scene.get("pressure",{}).get(name)
        if offsets is not None:
            offsets = pressure_samples(points, offsets)
            out.append("<!-- Tapered line follows the narrowing sheet section. -->")
        # A sewn band has width on the cloth. Its round caps must recede
        # with that cloth, including where they meet an oblique foreground edge.
        bound = name == "A-blouse-placket" or (owner.startswith("A-collar-") and line_class == "hem")
        # Clip the full pen footprint to the depth-visible blue iris.
        bound = bound or name.startswith("A-limbus-")
        if bound:
            key = html.escape(name) + "-support"
            out.append("<!-- Keep the sewn band on its visible support. -->")
            out.append(f'<defs><clipPath id="{key}">')
            out.extend(f'<use href="#{ref}"/>' for ref in fills[owner])
            out.append(f'</clipPath></defs><g id="{key}-ink" clip-path="url(#{key})">')
        for run_index, (lo, hi) in enumerate(runs):
            segment = dense[lo:hi + 1]
            if len(segment) < 2:
                continue
            if offsets is not None:
                d = pen_path(segment, offsets[lo:hi+1])
                out.append(f'<path id="{html.escape(name)}-{run_index}" data-class="{line_class}" '
                           f'd="{d}" fill="{color}" stroke="none"/>')
                drawn += 1
                continue
            d = "M " + " L ".join(f"{p[0]:.4f},{figure.HEIGHT - p[1]:.4f}" for p in segment)
            out.append(f'<path id="{html.escape(name)}-{run_index}" data-class="{line_class}" '
                       f'd="{d}" fill="none" stroke="{color}" stroke-width="{width:.2f}" '
                       f'stroke-linecap="round" stroke-linejoin="round"/>')
            drawn += 1
        if bound:
            out.append('</g>')
        clipped += 1
    # A camera-plane light field brightens both ink and dye. It neither
    # occludes surfaces nor takes part in the opaque depth competition.
    for light in scene.get("lights",()):
        key = light["name"]
        (a,b),(c,d) = light["axis"]
        out.append(f'<!-- {key}: {html.escape(light["intent"])} -->')
        out.append(f'<defs><linearGradient id="{key}-spectrum" gradientUnits="userSpaceOnUse" '
                   f'x1="{a}" y1="{b}" x2="{c}" y2="{d}">')
        for t,colour in light["stops"]:
            out.append(f'<stop offset="{t}" stop-color="{colour}"/>')
        out.append('</linearGradient></defs>')
        ray = "M "+" L ".join(f"{x:.4f},{y:.4f}" for x,y in light["rim"])+" Z"
        out.append(f'<path id="{key}" d="{ray}" fill="url(#{key}-spectrum)" '
                   'style="mix-blend-mode:screen"/>')
    out.append('</svg>')
    return "\n".join(out) + "\n", dict(regions=len(regions), marks=clipped, mark_paths=drawn,
                                       faces=len(faces))
