#!/usr/bin/env python3
"""Validate and render a small, self-contained SVG dialect with system librsvg.

Public API
----------
validate_svg(svg_text) -> None
    Raise TransferRenderError when input is outside the accepted safe subset.
render_svg(svg_text) -> PIL.Image.Image
    Render valid text SVG to an RGBA 768x768 image.
render_file(source, destination) -> None
    Read one SVG file and write one PNG file.

No browser is launched. Input is text only. The accepted dialect excludes network,
file references, CSS, scripts, raster images, filters, masks, clipping, and foreign
XML. Complexity limits are enforced before librsvg receives the document.
"""
from __future__ import annotations

import argparse
import ctypes
import ctypes.util
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Final

from PIL import Image
from io import BytesIO

WIDTH: Final = 768
HEIGHT: Final = 768
MAX_INPUT_CHARS: Final = 1_000_000
MAX_ELEMENTS: Final = 2_000
MAX_DEPTH: Final = 32
MAX_PATH_CHARS: Final = 120_000
MAX_TOTAL_PATH_CHARS: Final = 300_000
MAX_PATH_TOKENS: Final = 30_000
MAX_GRADIENTS: Final = 64
MAX_STOPS: Final = 32
MAX_COORDINATE: Final = 100_000.0
MAX_TRANSFORM_MAGNITUDE: Final = 10_000.0
SVG_NS: Final = "http://www.w3.org/2000/svg"

class TransferRenderError(ValueError):
    """The SVG is invalid, too complex, or outside the supported subset."""


_NUMBER = r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?"
_NUM = re.compile(_NUMBER)
_PATH_TOKEN = re.compile(rf"[MmLlHhVvCcSsQqTtAaZz]|{_NUMBER}")
_TRANSFORM = re.compile(r"([A-Za-z]+)\s*\(([^()]*)\)")
_PAINT_URL = re.compile(r"url\(\s*#([A-Za-z_][A-Za-z0-9_.-]{0,63})\s*\)\Z")
_ID = re.compile(r"[A-Za-z_][A-Za-z0-9_.-]{0,63}\Z")

_ALLOWED_TAGS = {
    "svg", "g", "defs", "path", "rect", "circle", "ellipse", "line",
    "polyline", "polygon", "linearGradient", "radialGradient", "stop",
}
_PAINT_ATTRS = {
    "opacity", "fill", "stroke", "stroke-width", "fill-opacity", "stroke-opacity",
    "fill-rule", "stroke-linecap", "stroke-linejoin",
}
_COMMON_ATTRS = _PAINT_ATTRS | {"id", "transform"}
_TAG_ATTRS = {
    "svg": _COMMON_ATTRS | {"width", "height", "viewBox", "preserveAspectRatio", "version"},
    "g": _COMMON_ATTRS,
    "defs": {"id"},
    "path": _COMMON_ATTRS | {"d"},
    "rect": _COMMON_ATTRS | {"x", "y", "width", "height", "rx", "ry"},
    "circle": _COMMON_ATTRS | {"cx", "cy", "r"},
    "ellipse": _COMMON_ATTRS | {"cx", "cy", "rx", "ry"},
    "line": _COMMON_ATTRS | {"x1", "y1", "x2", "y2"},
    "polyline": _COMMON_ATTRS | {"points"},
    "polygon": _COMMON_ATTRS | {"points"},
    "linearGradient": {"id", "x1", "y1", "x2", "y2", "gradientUnits", "spreadMethod"},
    "radialGradient": {"id", "cx", "cy", "r", "fx", "fy", "gradientUnits", "spreadMethod"},
    "stop": {"offset", "stop-color", "stop-opacity"},
}


def _fail(message: str) -> None:
    raise TransferRenderError(message)


def _number(text: str, name: str, *, limit: float = MAX_COORDINATE) -> float:
    if not isinstance(text, str) or not text.strip() or not _NUM.fullmatch(text.strip()):
        _fail(f"{name} must be a plain finite number")
    value = float(text)
    if not math.isfinite(value) or abs(value) > limit:
        _fail(f"{name} is outside the allowed numeric range")
    return value


def _number_list(text: str, name: str, *, limit: float = MAX_COORDINATE) -> list[float]:
    found = list(_NUM.finditer(text))
    if not found:
        _fail(f"{name} must contain numbers")
    cursor = 0
    result = []
    for match in found:
        if text[cursor:match.start()].strip(" ,\t\r\n"):
            _fail(f"{name} contains unsupported syntax")
        result.append(_number(match.group(), name, limit=limit))
        cursor = match.end()
    if text[cursor:].strip(" ,\t\r\n"):
        _fail(f"{name} contains unsupported syntax")
    return result


def _parse_path_commands(text: str) -> int:
    """Validate path tokenization and command budget without executing geometry."""
    if len(text) > MAX_PATH_CHARS:
        _fail("path data exceeds the per-path size limit")
    tokens = list(_PATH_TOKEN.finditer(text))
    if len(tokens) > MAX_PATH_TOKENS:
        _fail("path token count exceeds the limit")
    cursor = 0
    commands = 0
    for match in tokens:
        if text[cursor:match.start()].strip(" ,\t\r\n"):
            _fail("path data contains unsupported characters")
        token = match.group()
        if token[0].isalpha():
            if token not in "MmLlHhVvCcSsQqTtAaZz":
                _fail(f"unsupported path command {token!r}")
            commands += 1
        else:
            _number(token, "path coordinate")
        cursor = match.end()
    if text[cursor:].strip(" ,\t\r\n"):
        _fail("path data contains unsupported characters")
    if not tokens or not any(t.group() in ("M", "m") for t in tokens):
        _fail("path must begin with moveto")
    if commands > 4_096:
        _fail("path command count exceeds the limit")
    return len(tokens)


def _parse_transform(text: str) -> None:
    """Validate the small affine transform list accepted by the renderer."""
    cursor = 0
    count = 0
    while cursor < len(text):
        while cursor < len(text) and (text[cursor].isspace() or text[cursor] == ","):
            cursor += 1
        if cursor == len(text):
            break
        match = _TRANSFORM.match(text, cursor)
        if not match:
            _fail("transform syntax is unsupported")
        name = match.group(1)
        values = _number_list(match.group(2), "transform argument", limit=MAX_TRANSFORM_MAGNITUDE)
        expected = {"matrix": {6}, "translate": {1, 2}, "scale": {1, 2}, "rotate": {1, 3}}
        if name not in expected or len(values) not in expected[name]:
            _fail(f"unsupported {name!r} transform")
        if name == "rotate" and len(values) == 3 and max(abs(values[1]), abs(values[2])) > 4096:
            _fail("rotation center exceeds the allowed range")
        if name == "scale" and max(abs(v) for v in values) > 256:
            _fail("scale exceeds the allowed range")
        if name == "matrix" and max(abs(v) for v in values[:4]) > 256:
            _fail("matrix scale exceeds the allowed range")
        if name in ("matrix", "translate") and max(abs(v) for v in values[-2:]) > 8192:
            _fail("transform translation exceeds the allowed range")
        count += 1
        if count > 32:
            _fail("too many transforms on one element")
        cursor = match.end()
    if count == 0:
        _fail("empty transform")


def _paint_reference(value: str, attr: str) -> str | None:
    value = value.strip()
    if value == "none":
        return None
    if value.startswith("#") or value in _COLOR_NAMES or value.startswith("rgb("):
        _parse_color(value, attr)
        return None
    match = _PAINT_URL.fullmatch(value)
    if match:
        return match.group(1)
    _fail(f"{attr} must be none, a supported color, or url(#gradient-id)")


_COLOR_NAMES = {"black", "white", "red", "green", "blue", "yellow", "cyan", "magenta", "gray", "grey", "orange", "purple", "transparent"}


def _parse_color(value: str, name: str) -> tuple[int, int, int, int]:
    value = value.strip().lower()
    if value in _COLOR_NAMES:
        named = {
            "black": (0, 0, 0, 255), "white": (255, 255, 255, 255), "red": (255, 0, 0, 255),
            "green": (0, 128, 0, 255), "blue": (0, 0, 255, 255), "yellow": (255, 255, 0, 255),
            "cyan": (0, 255, 255, 255), "magenta": (255, 0, 255, 255), "gray": (128, 128, 128, 255),
            "grey": (128, 128, 128, 255), "orange": (255, 165, 0, 255), "purple": (128, 0, 128, 255),
            "transparent": (0, 0, 0, 0),
        }
        return named[value]
    if re.fullmatch(r"#[0-9a-f]{3}", value):
        return tuple(int(ch * 2, 16) for ch in value[1:]) + (255,)  # type: ignore[return-value]
    if re.fullmatch(r"#[0-9a-f]{6}", value):
        return tuple(int(value[i:i + 2], 16) for i in (1, 3, 5)) + (255,)  # type: ignore[return-value]
    rgb = re.fullmatch(r"rgb\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*\)", value)
    if rgb and all(int(v) <= 255 for v in rgb.groups()):
        return tuple(map(int, rgb.groups())) + (255,)  # type: ignore[return-value]
    _fail(f"{name} is not a supported color")


def _simple_length(value: str, name: str) -> float:
    if value.endswith("px"):
        value = value[:-2]
    return _number(value, name, limit=8192)


def _validate_tree(svg_text: str) -> tuple[ET.Element, dict[str, ET.Element]]:
    if not isinstance(svg_text, str):
        _fail("SVG input must be text")
    if len(svg_text) > MAX_INPUT_CHARS:
        _fail("SVG input exceeds the 1 MB text limit")
    if "\x00" in svg_text:
        _fail("NUL bytes are forbidden")
    # ElementTree does not fetch external entities, but rejecting declarations avoids
    # parser-dependent entity behavior before librsvg sees any document bytes.
    if "<!" in svg_text:
        _fail("DTD, entity declarations, and markup declarations are not allowed")
    if re.search(r"<\?(?!xml(?:\s|\?>))", svg_text, flags=re.IGNORECASE):
        _fail("processing instructions are not allowed")
    try:
        root = ET.fromstring(svg_text)
    except ET.ParseError as exc:
        _fail(f"malformed XML: {exc}")
    if root.tag not in ("svg", f"{{{SVG_NS}}}svg"):
        _fail("root element must be svg")

    ids: dict[str, ET.Element] = {}
    gradients: dict[str, ET.Element] = {}
    paint_refs: list[str] = []
    element_count = 0
    path_total = 0
    stack = [(root, 1, False)]
    while stack:
        node, depth, in_defs = stack.pop()
        element_count += 1
        if element_count > MAX_ELEMENTS:
            _fail("element count exceeds the limit")
        if depth > MAX_DEPTH:
            _fail("element nesting exceeds the depth limit")
        if not isinstance(node.tag, str):
            _fail("comments and non-element nodes are not supported")
        if node.tag.startswith("{"):
            namespace, local = node.tag[1:].split("}", 1)
            if namespace != SVG_NS:
                _fail("foreign XML namespaces are forbidden")
            tag = local
        else:
            tag = node.tag
        if tag not in _ALLOWED_TAGS:
            _fail(f"element <{tag}> is outside the supported SVG subset")
        if tag in ("linearGradient", "radialGradient", "stop") and not in_defs:
            _fail("gradients and stops must be inside <defs>")
        if tag == "defs" and depth != 2:
            _fail("<defs> must be a direct child of the root svg")
        if in_defs and tag not in ("defs", "linearGradient", "radialGradient", "stop"):
            _fail("defs may contain named gradients only")

        for attr, value in node.attrib.items():
            if attr.startswith("{") or ":" in attr:
                _fail("namespaced attributes and external link attributes are forbidden")
            if attr not in _TAG_ATTRS[tag]:
                _fail(f"attribute {attr!r} is outside the supported subset")
            if attr == "id":
                if not _ID.fullmatch(value) or value in ids:
                    _fail("ids must be unique short names")
                ids[value] = node
            elif attr in ("fill", "stroke"):
                ref = _paint_reference(value, attr)
                if ref:
                    paint_refs.append(ref)
            elif tag in ("linearGradient", "radialGradient") and attr in ("x1", "y1", "x2", "y2", "cx", "cy", "r", "fx", "fy"):
                _fraction(value, attr)
            elif attr == "stroke-width":
                if _number(value, attr, limit=2048) < 0:
                    _fail("stroke-width cannot be negative")
            elif attr in ("rx", "ry", "r", "cx", "cy", "x", "y", "x1", "y1", "x2", "y2", "fx", "fy"):
                _number(value, attr, limit=MAX_COORDINATE)
            elif attr in ("width", "height") and tag == "svg":
                if _simple_length(value, attr) <= 0:
                    _fail(f"root {attr} must be positive")
            elif attr == "viewBox":
                numbers = _number_list(value, "viewBox", limit=8192)
                if len(numbers) != 4 or numbers[2] < 1 or numbers[3] < 1:
                    _fail("viewBox must contain x, y, and width/height from 1 to 8192")
            elif attr == "preserveAspectRatio" and value not in ("xMidYMid meet", "xMidYMid", "none"):
                _fail("preserveAspectRatio must be xMidYMid meet or none")
            elif attr in ("opacity", "fill-opacity", "stroke-opacity"):
                if not 0 <= _number(value, attr, limit=1) <= 1:
                    _fail(f"{attr} must be from 0 to 1")
            elif attr == "fill-rule" and value not in ("nonzero", "evenodd"):
                _fail("fill-rule must be nonzero or evenodd")
            elif attr == "stroke-linecap" and value not in ("butt", "round"):
                _fail("stroke-linecap must be butt or round")
            elif attr == "stroke-linejoin" and value not in ("round", "miter", "bevel"):
                _fail("stroke-linejoin must be round, miter, or bevel")
            elif attr == "transform":
                _parse_transform(value)
            elif attr == "gradientUnits" and value != "objectBoundingBox":
                _fail("only objectBoundingBox gradients are supported")
            elif attr == "spreadMethod" and value != "pad":
                _fail("gradient spreadMethod must be pad")
            elif attr == "offset":
                _fraction(value, "gradient stop offset")
            elif attr == "stop-color":
                _parse_color(value, "stop-color")
            elif attr == "stop-opacity":
                if not 0 <= _number(value, "stop-opacity", limit=1) <= 1:
                    _fail("stop-opacity must be from 0 to 1")
            elif attr == "points":
                nums = _number_list(value, "points")
                if len(nums) < 4 or len(nums) % 2 or len(nums) > 8192:
                    _fail("points must contain 2 to 4096 coordinate pairs")
            elif attr == "d":
                path_total += len(value)
                if path_total > MAX_TOTAL_PATH_CHARS:
                    _fail("total path data exceeds the document limit")
                _parse_path_commands(value)
            elif attr == "version" and value not in ("1.1", "1.2"):
                _fail("unsupported SVG version")

        if tag in ("linearGradient", "radialGradient"):
            gid = node.get("id")
            if not gid:
                _fail("every gradient needs an id")
            if len(gradients) >= MAX_GRADIENTS:
                _fail("gradient count exceeds the limit")
            gradients[gid] = node
            stops = [c for c in list(node) if _local_name(c.tag) == "stop"]
            if len(stops) < 2 or len(stops) > MAX_STOPS:
                _fail("a gradient needs 2 to 32 direct stop children")
            if len(stops) != len(node):
                _fail("gradient children must all be stops")
            offsets = [_fraction(s.get("offset", "0"), "gradient stop offset") for s in stops]
            if any(a > b for a, b in zip(offsets, offsets[1:])):
                _fail("gradient stop offsets must be nondecreasing")
        if tag == "stop" and not node.get("stop-color"):
            _fail("gradient stops need stop-color")
        if tag in ("rect", "circle", "ellipse"):
            for dim in ("width", "height", "r", "rx", "ry"):
                if node.get(dim) is not None and _number(node.get(dim), dim) < 0:
                    _fail(f"{dim} cannot be negative")
        if tag == "defs" and node.text and node.text.strip():
            _fail("text nodes are forbidden")
        if node.text and node.text.strip():
            _fail("text nodes and embedded content are forbidden")
        for child in list(node):
            if child.tail and child.tail.strip():
                _fail("text nodes and embedded content are forbidden")
            stack.append((child, depth + 1, in_defs or tag == "defs"))
    for ref in paint_refs:
        if ref not in gradients:
            _fail(f"paint references unknown local gradient #{ref}")
    return root, gradients


def _local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def _fraction(text: str, name: str) -> float:
    text = text.strip()
    if text.endswith("%"):
        value = _number(text[:-1], name, limit=100_000) / 100
    else:
        value = _number(text, name, limit=1000)
    if not 0 <= value <= 1:
        _fail(f"{name} must be between 0 and 1")
    return value


def validate_svg(svg_text: str) -> None:
    """Validate the constrained SVG text without rendering or accessing resources."""
    _validate_tree(svg_text)


class _CairoRectangle(ctypes.Structure):
    _fields_ = [("x", ctypes.c_double), ("y", ctypes.c_double),
                ("width", ctypes.c_double), ("height", ctypes.c_double)]


_WRITE_CALLBACK = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.POINTER(ctypes.c_ubyte), ctypes.c_uint)


def _libraries():
    rsvg_name = ctypes.util.find_library("rsvg-2")
    cairo_name = ctypes.util.find_library("cairo")
    gobject_name = ctypes.util.find_library("gobject-2.0")
    glib_name = ctypes.util.find_library("glib-2.0")
    if not all((rsvg_name, cairo_name, gobject_name, glib_name)):
        _fail("system librsvg, cairo, and GLib libraries are required")
    rsvg, cairo = ctypes.CDLL(rsvg_name), ctypes.CDLL(cairo_name)
    gobject, glib = ctypes.CDLL(gobject_name), ctypes.CDLL(glib_name)
    rsvg.rsvg_handle_new_from_data.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.POINTER(ctypes.c_void_p)]
    rsvg.rsvg_handle_new_from_data.restype = ctypes.c_void_p
    rsvg.rsvg_handle_render_document.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(_CairoRectangle), ctypes.POINTER(ctypes.c_void_p)]
    rsvg.rsvg_handle_render_document.restype = ctypes.c_int
    cairo.cairo_image_surface_create.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int]
    cairo.cairo_image_surface_create.restype = ctypes.c_void_p
    cairo.cairo_create.argtypes = [ctypes.c_void_p]
    cairo.cairo_create.restype = ctypes.c_void_p
    cairo.cairo_status.argtypes = [ctypes.c_void_p]
    cairo.cairo_status.restype = ctypes.c_int
    cairo.cairo_surface_status.argtypes = [ctypes.c_void_p]
    cairo.cairo_surface_status.restype = ctypes.c_int
    cairo.cairo_surface_write_to_png_stream.argtypes = [ctypes.c_void_p, _WRITE_CALLBACK, ctypes.c_void_p]
    cairo.cairo_surface_write_to_png_stream.restype = ctypes.c_int
    cairo.cairo_destroy.argtypes = [ctypes.c_void_p]
    cairo.cairo_surface_destroy.argtypes = [ctypes.c_void_p]
    gobject.g_object_unref.argtypes = [ctypes.c_void_p]
    glib.g_error_free.argtypes = [ctypes.c_void_p]
    return rsvg, cairo, gobject, glib


def _gerror_message(error: ctypes.c_void_p, glib) -> str:
    if not error:
        return "librsvg rejected the document"
    class GError(ctypes.Structure):
        _fields_ = [("domain", ctypes.c_uint), ("code", ctypes.c_int), ("message", ctypes.c_char_p)]
    message = ctypes.cast(error, ctypes.POINTER(GError)).contents.message
    text = message.decode("utf-8", "replace") if message else "librsvg error"
    glib.g_error_free(error)
    return text[:500]


def render_svg(svg_text: str) -> Image.Image:
    """Render validated SVG text to a transparent RGBA image of exactly 768x768."""
    _validate_tree(svg_text)
    rsvg, cairo, gobject, glib = _libraries()
    raw = svg_text.encode("utf-8")
    raw_buffer = ctypes.create_string_buffer(raw)
    error = ctypes.c_void_p()
    handle = rsvg.rsvg_handle_new_from_data(raw_buffer, len(raw), ctypes.byref(error))
    if not handle:
        _fail(_gerror_message(error, glib))
    surface = cairo.cairo_image_surface_create(0, WIDTH, HEIGHT)  # CAIRO_FORMAT_ARGB32
    if not surface or cairo.cairo_surface_status(surface) != 0:
        gobject.g_object_unref(handle)
        if surface:
            cairo.cairo_surface_destroy(surface)
        _fail("could not allocate the fixed 768x768 render surface")
    context = cairo.cairo_create(surface)
    try:
        if cairo.cairo_status(context) != 0:
            _fail("could not create a cairo render context")
        viewport = _CairoRectangle(0.0, 0.0, float(WIDTH), float(HEIGHT))
        error = ctypes.c_void_p()
        ok = rsvg.rsvg_handle_render_document(handle, context, ctypes.byref(viewport), ctypes.byref(error))
        if not ok:
            _fail(_gerror_message(error, glib))
        payload = bytearray()
        @_WRITE_CALLBACK
        def write_png(_closure, data, length):
            try:
                payload.extend(ctypes.string_at(data, length))
                return 0
            except Exception:
                return 1
        status = cairo.cairo_surface_write_to_png_stream(surface, write_png, None)
        if status != 0:
            _fail(f"cairo PNG encoding failed with status {status}")
        image = Image.open(BytesIO(payload)).convert("RGBA")
        if image.size != (WIDTH, HEIGHT):
            _fail("renderer returned unexpected image dimensions")
        return image
    finally:
        cairo.cairo_destroy(context)
        cairo.cairo_surface_destroy(surface)
        gobject.g_object_unref(handle)


def render_file(source: str | Path, destination: str | Path) -> None:
    """Read one UTF-8 SVG file and write one 768x768 PNG file."""
    source, destination = Path(source), Path(destination)
    try:
        raw = source.read_bytes()
    except OSError as exc:
        _fail(f"cannot read input SVG: {exc}")
    if len(raw) > MAX_INPUT_CHARS * 4:
        _fail("SVG file exceeds the 1 MB text limit")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        _fail(f"SVG input must be UTF-8 text: {exc}")
    image = render_svg(text)
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        image.save(destination, format="PNG", optimize=False)
    except OSError as exc:
        _fail(f"cannot write output PNG: {exc}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate and render safe text SVG to a 768x768 PNG using system librsvg.")
    parser.add_argument("input_svg", help="UTF-8 text SVG file")
    parser.add_argument("output_png", help="destination PNG file")
    args = parser.parse_args(argv)
    try:
        render_file(args.input_svg, args.output_png)
    except TransferRenderError as exc:
        print(f"transfer-render: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
