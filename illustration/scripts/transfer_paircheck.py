"""Measure contact between author-selected SVG parts without changing geometry.

The model supplies 1-based element-number pairs. Distances are pixel estimates on
librsvg's 768px raster, using a Chebyshev expansion search (subpixel gaps vanish).
"""
from __future__ import annotations

import copy
import xml.etree.ElementTree as ET
from typing import Any

import numpy as np

from scripts import transfer_render

_SHAPES = {"path", "rect", "circle", "ellipse", "line", "polyline", "polygon"}
_INDEXABLE = _SHAPES | {"g"}


def _name(node: ET.Element) -> str:
    return node.tag.rsplit("}", 1)[-1]


def _indexed(root: ET.Element) -> list[ET.Element]:
    return [node for node in root.iter() if _name(node) in _INDEXABLE]


def index_svg(svg: str) -> str:
    """Return an SVG source view with temporary 1-based data-n on groups/shapes."""
    transfer_render.validate_svg(svg)
    root = ET.fromstring(svg)
    for number, node in enumerate(_indexed(root), 1):
        node.set("data-n", str(number))
    return ET.tostring(root, encoding="unicode")


def _isolated_svg(root: ET.Element, target: ET.Element) -> str:
    """Keep root, all defs, target and its ancestors, preserving their transforms."""
    parent: dict[ET.Element, ET.Element] = {}
    for item in root.iter():
        for child in list(item):
            parent[child] = item
    chain: list[ET.Element] = []
    current = target
    while current is not root:
        chain.append(current)
        current = parent[current]
    chain.reverse()

    def shallow(node: ET.Element) -> ET.Element:
        clone = ET.Element(node.tag, dict(node.attrib))
        clone.text = node.text
        return clone

    out = shallow(root)
    # Retain defs in place when they are direct root children, as required by the
    # supported SVG subset and by paint URL resolution.
    for child in list(root):
        if _name(child) == "defs":
            out.append(copy.deepcopy(child))
    dest = out
    for depth, node in enumerate(chain):
        cloned = copy.deepcopy(node) if depth == len(chain) - 1 else shallow(node)
        dest.append(cloned)
        dest = cloned
    return ET.tostring(out, encoding="unicode")


def _mask(root: ET.Element, node: ET.Element) -> np.ndarray:
    image = transfer_render.render_svg(_isolated_svg(root, node))
    return np.asarray(image.getchannel("A"), dtype=np.uint8) > 0


def _bbox(mask: np.ndarray) -> dict[str, int] | None:
    ys, xs = np.nonzero(mask)
    if len(xs) == 0:
        return None
    return {"x": int(xs.min()), "y": int(ys.min()), "width": int(xs.max() - xs.min() + 1), "height": int(ys.max() - ys.min() + 1)}


def _nearest(a: np.ndarray, b: np.ndarray, limit: int = 64) -> dict[str, Any]:
    """Approximate closest pixel endpoints by Chebyshev-radius dilation."""
    ys, xs = np.nonzero(a)
    by, bx = np.nonzero(b)
    h, w = a.shape
    frontier = np.zeros((h, w), dtype=bool)
    frontier[ys, xs] = True
    reached = frontier & b
    if reached.any():
        y, x = np.argwhere(reached)[0]
        return {"pixels": 0, "approximate": True, "endpoints": [[int(x), int(y)], [int(x), int(y)]]}
    for radius in range(1, limit + 1):
        padded = np.pad(frontier, 1)
        frontier = np.logical_or.reduce([padded[dy:dy+h, dx:dx+w] for dy in range(3) for dx in range(3)])
        reached = frontier & b
        if reached.any():
            y, x = np.argwhere(reached)[0]
            # Find a source pixel in the local square. Endpoint order is source,target.
            y0, y1 = max(0, y-radius), min(h, y+radius+1)
            x0, x1 = max(0, x-radius), min(w, x+radius+1)
            local = a[y0:y1, x0:x1]
            sy, sx = np.argwhere(local)[0]
            return {"pixels": radius, "approximate": True, "metric": "Chebyshev pixel expansion", "endpoints": [[int(sx+x0), int(sy+y0)], [int(x), int(y)]]}
    return {"pixels": None, "approximate": True, "metric": "Chebyshev pixel expansion", "limit": limit, "endpoints": None}


def measure(svg: str, pairs: list[list[int]]) -> list[dict[str, Any]]:
    """Measure overlap, approximate gap and boxes for supplied 1-based node pairs."""
    transfer_render.validate_svg(svg)
    if not isinstance(pairs, list) or len(pairs) > 12:
        raise ValueError("pairs must be a list containing at most 12 pairs")
    root = ET.fromstring(svg)
    nodes = _indexed(root)
    result = []
    for pair in pairs:
        if (not isinstance(pair, list) or len(pair) != 2 or
                any(type(i) is not int for i in pair) or
                any(i < 1 or i > len(nodes) for i in pair)):
            raise ValueError("each pair must contain two valid 1-based element numbers")
        left, right = pair
        a_node, b_node = nodes[left - 1], nodes[right - 1]
        ancestry = {a_node}
        cur = a_node
        parents = {child: par for par in root.iter() for child in list(par)}
        while cur in parents:
            cur = parents[cur]
            ancestry.add(cur)
        cur = b_node
        parent_child = cur in ancestry
        while cur in parents:
            cur = parents[cur]
            if cur is a_node:
                parent_child = True
            if cur is b_node:
                parent_child = True
        base: dict[str, Any] = {"pair": [left, right], "elements": [_name(a_node), _name(b_node)]}
        if left == right:
            base.update(status="same_element", overlap_pixels=None, gap=None, boxes=[_bbox(_mask(root, a_node))] * 2)
            result.append(base)
            continue
        ma, mb = _mask(root, a_node), _mask(root, b_node)
        ba, bb = _bbox(ma), _bbox(mb)
        base["boxes"] = [ba, bb]
        if ba is None or bb is None:
            base.update(status="transparent", overlap_pixels=0, gap=None)
        else:
            overlap = ma & mb
            count = int(overlap.sum())
            if parent_child:
                status = "parent_child_overlap" if count else "parent_child_disjoint"
            else:
                status = "overlap" if count else "separate"
            base.update(status=status, overlap_pixels=count, gap=None if count else _nearest(ma, mb))
        result.append(base)
    return result
