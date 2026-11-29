#!/usr/bin/env python3
"""Render SVG at its intrinsic pixel size with system librsvg + Cairo (CPU only)."""
import argparse
import ctypes as c
from ctypes.util import find_library
from pathlib import Path


class Rectangle(c.Structure):
    _fields_ = [(name, c.c_double) for name in ('x', 'y', 'width', 'height')]


class GError(c.Structure):
    _fields_ = [('domain', c.c_uint), ('code', c.c_int), ('message', c.c_char_p)]


def api(library, name, result, *args):
    fn = getattr(library, name)
    fn.restype = result
    fn.argtypes = args
    return fn


def library(name):
    filename = find_library(name)
    if not filename:
        raise RuntimeError(f'missing system library: {name}')
    return c.CDLL(filename)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('svg', type=Path)
    parser.add_argument('png', type=Path)
    options = parser.parse_args()
    rsvg, cairo, glib, gobject = map(library, ('rsvg-2', 'cairo', 'glib-2.0', 'gobject-2.0'))
    ptr = c.c_void_p
    err = c.POINTER(GError)()
    free_error = api(glib, 'g_error_free', None, c.POINTER(GError))

    def checked(ok):
        if ok:
            return ok
        reason = err.contents.message.decode() if err else 'unspecified librsvg failure'
        if err:
            free_error(err)
        raise RuntimeError(reason)

    from_bytes = api(rsvg, 'rsvg_handle_new_from_data', ptr, c.c_char_p, c.c_size_t, c.POINTER(type(err)))
    dimensions = api(rsvg, 'rsvg_handle_get_intrinsic_size_in_pixels', c.c_int, ptr,
                     c.POINTER(c.c_double), c.POINTER(c.c_double))
    render = api(rsvg, 'rsvg_handle_render_document', c.c_int, ptr, ptr, c.POINTER(Rectangle), c.POINTER(type(err)))
    unref = api(gobject, 'g_object_unref', None, ptr)
    create_surface = api(cairo, 'cairo_image_surface_create', ptr, c.c_int, c.c_int, c.c_int)
    destroy_surface = api(cairo, 'cairo_surface_destroy', None, ptr)
    create = api(cairo, 'cairo_create', ptr, ptr)
    destroy = api(cairo, 'cairo_destroy', None, ptr)
    status = api(cairo, 'cairo_surface_status', c.c_int, ptr)
    write_png = api(cairo, 'cairo_surface_write_to_png', c.c_int, ptr, c.c_char_p)
    status_text = api(cairo, 'cairo_status_to_string', c.c_char_p, c.c_int)

    def check_cairo(code):
        if code:
            raise RuntimeError(status_text(code).decode())

    svg = options.svg.read_bytes()
    handle = checked(from_bytes(svg, len(svg), c.byref(err)))
    try:
        w, h = c.c_double(), c.c_double()
        if not dimensions(handle, c.byref(w), c.byref(h)):
            raise RuntimeError('SVG must specify intrinsic pixel dimensions')
        width, height = int(w.value), int(h.value)
        if not 0 < width == w.value <= 16384 or not 0 < height == h.value <= 16384:
            raise RuntimeError('SVG pixel dimensions must be integral and between 1 and 16384')
        surface = create_surface(0, width, height)  # CAIRO_FORMAT_ARGB32
        try:
            check_cairo(status(surface))
            context = create(surface)
            try:
                viewport = Rectangle(0, 0, width, height)
                checked(render(handle, context, c.byref(viewport), c.byref(err)))
            finally:
                destroy(context)
            check_cairo(write_png(surface, bytes(options.png)))
        finally:
            destroy_surface(surface)
    finally:
        unref(handle)


if __name__ == '__main__':
    main()
