"""Colour helpers: hex triples, mixing, and the shade/light taste of one swatch.

Deliberately tiny. In the cel pipeline the *number* of cells and where their boundary falls are the
drawing decisions, so the code that could make them continuous is exactly what must not exist here.
"""
import numpy as np


def rgb(code):
    code = code.lstrip("#")
    return tuple(int(code[i:i + 2], 16) for i in (0, 2, 4))


def hexed(rgb3):
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(round(v)))) for v in rgb3)


def mix(a, b, t):
    t = max(0.0, min(1.0, t))
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def shade(code, k):
    """k < 1 darkens toward black; k > 1 lifts toward white."""
    c = rgb(code)
    if k <= 1.0:
        return hexed(mix((0, 0, 0), c, k))
    return hexed(mix(c, (255, 255, 255), min(1.0, k - 1.0)))


def light_dir(yaw=32.0, pitch=54.0):
    """A three-dimensional key direction as the paper sees it (x right, y down)."""
    y, p = np.radians(yaw), np.radians(pitch)
    v = np.array([np.sin(y) * np.cos(p), -np.cos(y) * np.cos(p)])
    return v / np.linalg.norm(v)
