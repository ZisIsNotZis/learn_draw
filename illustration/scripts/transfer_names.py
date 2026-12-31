"""Conservative compiler for decorative SVG identifiers in the transfer dialect."""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET

from scripts import transfer_render as tr


def normalize_ids(svg: str) -> str:
    """Normalize only decorative IDs while preserving the transfer SVG's visuals.

    Paint references are restricted to the existing transfer dialect's fill/stroke
    url(#id) syntax and resolve only to one globally unique gradient definition.
    Gradient names and paint references are never rewritten.
    """
    try:
        tr.validate_svg(svg)
        return svg
    except tr.TransferRenderError:
        pass

    # Retain transfer_render's explicit XML hardening and size checks before parsing.
    if not isinstance(svg, str):
        raise tr.TransferRenderError("SVG input must be text")
    if len(svg) > tr.MAX_INPUT_CHARS:
        raise tr.TransferRenderError("SVG input exceeds the 1 MB text limit")
    if "\x00" in svg or "<!" in svg or "<!--" in svg:
        raise tr.TransferRenderError("unsafe XML declarations or NUL bytes are forbidden")
    if re.search(r"<\?(?!xml(?:\s|\?>))", svg, flags=re.IGNORECASE):
        raise tr.TransferRenderError("processing instructions are not allowed")
    try:
        root = ET.fromstring(svg)
    except ET.ParseError as exc:
        raise tr.TransferRenderError(f"malformed XML: {exc}") from exc

    gradients: list[ET.Element] = []
    paints: list[str] = []
    ids: list[tuple[ET.Element, str]] = []
    nodes = list(root.iter())
    if len(nodes) > tr.MAX_ELEMENTS:
        raise tr.TransferRenderError("element count exceeds the limit")
    stack = [(root, 1)]
    while stack:
        current, depth = stack.pop()
        if depth > tr.MAX_DEPTH:
            raise tr.TransferRenderError("element nesting exceeds the depth limit")
        stack.extend((child, depth + 1) for child in current)
    for node in nodes:
        if not isinstance(node.tag, str):
            raise tr.TransferRenderError("comments and non-element nodes are not supported")
        local = tr._local_name(node.tag)
        if local in ("linearGradient", "radialGradient"):
            gradients.append(node)
        if "id" in node.attrib:
            ids.append((node, node.attrib["id"]))
        for attr in ("fill", "stroke"):
            value = node.get(attr)
            if value is not None:
                ref = tr._paint_reference(value, attr)
                if ref is not None:
                    paints.append(ref)

    # A safe probe proves that every issue besides ID syntax/uniqueness is rejected
    # by the canonical validator. Keep gradients unchanged in the probe.
    gradient_ids = [node.get("id") for node in gradients]
    if any(gid is None or not tr._ID.fullmatch(gid) for gid in gradient_ids):
        raise tr.TransferRenderError("gradient ids must be valid short names")
    if len(set(gradient_ids)) != len(gradient_ids):
        raise tr.TransferRenderError("duplicate gradient ids are ambiguous")
    if any(ref not in set(gradient_ids) for ref in paints):
        raise tr.TransferRenderError("paint reference must target one unique gradient")

    # Change all non-gradient IDs to unique probe values and validate the full tree.
    probe = ET.fromstring(ET.tostring(root, encoding="unicode"))
    serial = 0
    protected = {v for v in gradient_ids if v is not None}
    for node in probe.iter():
        if "id" in node.attrib and tr._local_name(node.tag) not in ("linearGradient", "radialGradient"):
            while f"probe_{serial}" in protected:
                serial += 1
            node.set("id", f"probe_{serial}")
            protected.add(f"probe_{serial}")
            serial += 1
    try:
        tr.validate_svg(ET.tostring(probe, encoding="unicode"))
    except tr.TransferRenderError:
        raise

    used = set(gradient_ids)
    used.update(paints)
    serial = 0
    changed = False
    for node, old in ids:
        if tr._local_name(node.tag) in ("linearGradient", "radialGradient"):
            continue
        if tr._ID.fullmatch(old) and old not in used:
            used.add(old)
            continue
        while True:
            candidate = f"decor_{serial}"
            serial += 1
            if candidate not in used:
                break
        node.set("id", candidate)
        used.add(candidate)
        changed = True
    if not changed:
        raise tr.TransferRenderError("input is invalid for a reason other than decorative IDs")

    result = ET.tostring(root, encoding="unicode")
    tr.validate_svg(result)
    return result
