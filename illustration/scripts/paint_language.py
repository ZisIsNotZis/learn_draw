"""Safe declarative painter for model-authored full-canvas compositions.

The input is bounded JSON data. It is never imported, evaluated, or executed.
"""
from __future__ import annotations

import json
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

from scripts.transfer_render import render_svg, validate_svg

NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
COLOR = re.compile(r"#[0-9a-fA-F]{6}\Z")
PATH = re.compile(r"[MmLlHhVvCcQqTtAaZz0-9eE.,+\-\s]+\Z")


def _num(x: Any, lo: float, hi: float, where: str) -> float:
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or not lo <= x <= hi:
        raise ValueError(f"{where} outside {lo}..{hi}")
    return float(x)


def _color(x: Any, where: str) -> str:
    if not isinstance(x, str) or not COLOR.fullmatch(x):
        raise ValueError(f"{where} must be #RRGGBB")
    return x.lower()


def _path(x: Any, where: str) -> str:
    if not isinstance(x, str) or not x or len(x) > 6000 or not PATH.fullmatch(x):
        raise ValueError(f"{where} must be bounded SVG path geometry")
    return x


def _gradient(defs: ET.Element, spec: dict, index: int) -> str:
    mode = spec.get("mode", "linear")
    gid = f"paint{index}"
    if mode == "linear":
        node = ET.SubElement(defs, f"{{{NS}}}linearGradient", {
            "id": gid, "gradientUnits": "objectBoundingBox",
            "x1": str(_num(spec.get("x1", 0), -2, 3, "x1")),
            "y1": str(_num(spec.get("y1", 0), -2, 3, "y1")),
            "x2": str(_num(spec.get("x2", 1), -2, 3, "x2")),
            "y2": str(_num(spec.get("y2", 1), -2, 3, "y2")),
        })
    elif mode == "radial":
        node = ET.SubElement(defs, f"{{{NS}}}radialGradient", {
            "id": gid, "gradientUnits": "objectBoundingBox",
            "cx": str(_num(spec.get("cx", .5), -2, 3, "cx")),
            "cy": str(_num(spec.get("cy", .5), -2, 3, "cy")),
            "r": str(_num(spec.get("r", .5), .001, 3, "r")),
        })
    else:
        raise ValueError("gradient mode must be linear or radial")
    stops = spec.get("stops")
    if not isinstance(stops, list) or not 2 <= len(stops) <= 12:
        raise ValueError("gradient needs 2..12 stops")
    prev = -1.0
    for stop in stops:
        if not isinstance(stop, dict):
            raise ValueError("gradient stop must be an object")
        at = _num(stop.get("at"), 0, 1, "stop position")
        if at < prev:
            raise ValueError("gradient stops must be ordered")
        prev = at
        ET.SubElement(node, f"{{{NS}}}stop", {
            "offset": f"{at:g}", "stop-color": _color(stop.get("color"), "stop color"),
            "stop-opacity": f"{_num(stop.get('opacity', 1), 0, 1, 'stop opacity'):g}",
        })
    return f"url(#{gid})"


def _form(parent: ET.Element, item: dict, fill: str) -> None:
    attrs = {"d": _path(item.get("d"), "form path"), "fill": fill}
    if item.get("stroke", "none") != "none":
        attrs["stroke"] = _color(item["stroke"], "form stroke")
        attrs["stroke-width"] = f"{_num(item.get('stroke_width', 1), .25, 60, 'stroke width'):g}"
        attrs["stroke-linejoin"] = "round"
    attrs["opacity"] = f"{_num(item.get('opacity', 1), 0, 1, 'opacity'):g}"
    ET.SubElement(parent, f"{{{NS}}}path", attrs)


def _cubic_points(d: str, count: int = 64) -> list[tuple[float, float]]:
    # Gesture geometry is exactly one absolute cubic: M x y C x y x y x y.
    tokens = re.findall(r"[A-Za-z]|[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?", d)
    if len(tokens) != 10 or tokens[0] != "M" or tokens[3] != "C":
        raise ValueError("gesture path must be M x y C x y x y x y")
    p = [float(x) for x in (tokens[1:3] + tokens[4:10])]
    if any(abs(x) > 1100 for x in p):
        raise ValueError("gesture coordinates outside bounds")
    p0, p1, p2, p3 = (tuple(p[i:i+2]) for i in (0, 2, 4, 6))
    pts = []
    for i in range(count + 1):
        t = i / count
        q = 1 - t
        pts.append(tuple(q**3*p0[k] + 3*q*q*t*p1[k] + 3*q*t*t*p2[k] + t**3*p3[k] for k in (0, 1)))
    return pts


def _gesture(parent: ET.Element, item: dict) -> int:
    pts = _cubic_points(_path(item.get("d"), "gesture path"))
    count = int(_num(item.get("count"), 3, 28, "strand count"))
    width = _num(item.get("width"), 4, 240, "gesture width")
    colors = item.get("colors")
    if not isinstance(colors, list) or not 1 <= len(colors) <= 8:
        raise ValueError("gesture colors needs 1..8 colors")
    colors = [_color(c, "gesture color") for c in colors]
    wobble = _num(item.get("wobble", .18), 0, 1, "wobble")
    broken = _num(item.get("broken", .15), 0, .85, "broken")
    opacity = _num(item.get("opacity", .8), .08, 1, "gesture opacity")
    fine = max(.7, width / count * .88)
    # Each strand follows the authored cubic, offset by its local normal.
    # Variation is deterministic and bounded, so replay is byte-stable.
    for strand in range(count):
        u = 0 if count == 1 else strand / (count - 1)
        center = (u - .5) * width
        coords = []
        for i, (x, y) in enumerate(pts):
            dx = pts[min(i+1, len(pts)-1)][0] - pts[max(i-1, 0)][0]
            dy = pts[min(i+1, len(pts)-1)][1] - pts[max(i-1, 0)][1]
            length = math.hypot(dx, dy) or 1
            phase = strand * 2.399963 + i * .19
            offset = center + math.sin(phase) * wobble * width * .035
            coords.append((x - dy/length*offset, y + dx/length*offset))
        d = "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in coords)
        # A sparse, gradual color/opacity rhythm keeps strands from reading as a ruler.
        color = colors[(strand * len(colors)) // count]
        attrs = {"d": d, "fill": "none", "stroke": color,
                 "stroke-width": f"{fine * (0.77 + .23 * math.sin(strand * 1.71 + .7)):g}",
                 "stroke-linecap": "round", "stroke-linejoin": "round",
                 "opacity": f"{opacity * (0.78 + 0.22 * math.sin(strand * 2.13 + 1.2)):g}"}
        if broken > .2 and strand % 3 == 1:
            gap = max(1, int(5 + 17 * broken))
            middle = len(coords) // 2
            left = max(2, middle - gap)
            right = min(len(coords) - 2, middle + gap)
            attrs["d"] = ("M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in coords[:left + 1])
                          + " M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in coords[right:]))
        ET.SubElement(parent, f"{{{NS}}}path", attrs)
    return count


def compile_document(data: Any) -> tuple[str, dict[str, int]]:
    if not isinstance(data, dict) or data.get("version") != 1:
        raise ValueError("expected paint-language document version 1")
    items = data.get("items")
    if not isinstance(items, list) or not 1 <= len(items) <= 180:
        raise ValueError("items must contain 1..180 layers")
    total_geometry = 0
    declared_strands = 0
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("each item must be an object")
        total_geometry += len(_path(item.get("d"), "item path"))
        if total_geometry > 120_000:
            raise ValueError("total authored geometry exceeds 120000 characters")
        if item.get("kind") == "gesture":
            declared_strands += int(_num(item.get("count"), 3, 28, "strand count"))
            if declared_strands > 220:
                raise ValueError("generated strand budget exceeds 220")
    root = ET.Element(f"{{{NS}}}svg", {"width": "768", "height": "768", "viewBox": "0 0 768 768", "version": "1.1"})
    defs = ET.SubElement(root, f"{{{NS}}}defs")
    paint_n = 0
    # First compile gradients so every paint reference is local and deterministic.
    fills: dict[int, str] = {}
    for i, item in enumerate(items):
        if not isinstance(item, dict):
            raise ValueError("each item must be an object")
        if item.get("kind") == "form":
            paint = item.get("paint", "#777777")
            if isinstance(paint, dict):
                fills[i] = _gradient(defs, paint, paint_n)
                paint_n += 1
            else:
                fills[i] = _color(paint, "form paint")
        elif item.get("kind") != "gesture":
            raise ValueError("item kind must be form or gesture")
    if not list(defs):
        root.remove(defs)
    gesture_strands = 0
    for i, item in enumerate(items):
        kind = item["kind"]
        group = ET.SubElement(root, f"{{{NS}}}g", {"id": f"layer{i+1}"})
        if kind == "form":
            _form(group, item, fills[i])
        else:
            gesture_strands += _gesture(group, item)
    svg = ET.tostring(root, encoding="unicode")
    validate_svg(svg)
    return svg, {"forms": sum(i["kind"] == "form" for i in items), "gestures": sum(i["kind"] == "gesture" for i in items), "generated_strands": gesture_strands}


def parse_response(text: str) -> Any:
    raw = text.strip()
    if raw.startswith("```"):
        raw = re.sub(r"\A```(?:json)?\s*|\s*```\Z", "", raw).strip()
    if len(raw) > 500_000:
        raise ValueError("response exceeds document limit")
    return json.loads(raw)


def compile_file(source: Path, svg_path: Path, png_path: Path) -> dict[str, int]:
    svg, counts = compile_document(parse_response(source.read_text(encoding="utf-8")))
    svg_path.write_text(svg, encoding="utf-8")
    image = render_svg(svg)
    image.save(png_path, format="PNG", optimize=False)
    return counts
