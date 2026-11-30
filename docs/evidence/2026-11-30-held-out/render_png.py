# SPDX-License-Identifier: AGPL-3.0-or-later
"""Rasterize an SVG with the system CPU librsvg/cairo libraries (no Python packages)."""
import argparse
import ctypes as C
import ctypes.util
import os
from pathlib import Path


class Viewport(C.Structure):
    _fields_ = [(axis, C.c_double) for axis in ('x', 'y', 'width', 'height')]


class GError(C.Structure):
    _fields_ = [('domain', C.c_uint), ('code', C.c_int), ('message', C.c_char_p)]


def library(name):
    path = ctypes.util.find_library(name)
    if path is None:
        raise OSError(f'Cannot find system library {name}')
    return C.CDLL(path)


def bind(lib, name, result, *args):
    func = getattr(lib, name)
    func.restype = result
    func.argtypes = args
    return func


def render(src, dst, width, height):
    rsvg, cairo, gobject, glib = map(library, ('rsvg-2', 'cairo', 'gobject-2.0', 'glib-2.0'))
    ptr, string, integer = C.c_void_p, C.c_char_p, C.c_int
    error_ptr = C.POINTER(GError)
    new_svg = bind(rsvg, 'rsvg_handle_new_from_file', ptr, string, C.POINTER(error_ptr))
    draw = bind(rsvg, 'rsvg_handle_render_document', integer, ptr, ptr, C.POINTER(Viewport), C.POINTER(error_ptr))
    unref = bind(gobject, 'g_object_unref', None, ptr)
    free_error = bind(glib, 'g_error_free', None, error_ptr)
    new_surface = bind(cairo, 'cairo_image_surface_create', ptr, integer, integer, integer)
    close_surface = bind(cairo, 'cairo_surface_destroy', None, ptr)
    surface_status = bind(cairo, 'cairo_surface_status', integer, ptr)
    new_context = bind(cairo, 'cairo_create', ptr, ptr)
    close_context = bind(cairo, 'cairo_destroy', None, ptr)
    context_status = bind(cairo, 'cairo_status', integer, ptr)
    error_string = bind(cairo, 'cairo_status_to_string', string, integer)
    write_png = bind(cairo, 'cairo_surface_write_to_png', integer, ptr, string)

    error = error_ptr()

    def fail_svg():
        if not error:
            raise OSError('librsvg failed without an error message')
        message = error.contents.message.decode(errors='replace')
        free_error(error)
        raise OSError(message)

    def check_cairo(status):
        if status:
            raise OSError(error_string(status).decode(errors='replace'))

    svg = new_svg(os.fsencode(src), C.byref(error))
    if not svg:
        fail_svg()
    try:
        surface = new_surface(0, width, height)  # CAIRO_FORMAT_ARGB32
        try:
            check_cairo(surface_status(surface))
            ctx = new_context(surface)
            try:
                check_cairo(context_status(ctx))
                viewport = Viewport(0, 0, width, height)
                if not draw(svg, ctx, C.byref(viewport), C.byref(error)):
                    fail_svg()
                check_cairo(context_status(ctx))
                check_cairo(write_png(surface, os.fsencode(dst)))
            finally:
                close_context(ctx)
        finally:
            close_surface(surface)
    finally:
        unref(svg)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('svg', type=Path)
    parser.add_argument('png', type=Path)
    parser.add_argument('width', type=int)
    parser.add_argument('height', type=int)
    args = parser.parse_args()
    if not (0 < args.width <= 16_384 and 0 < args.height <= 16_384):
        parser.error('width and height must be in 1..16384')
    try:
        render(args.svg.resolve(strict=True), args.png.resolve(), args.width, args.height)
    except (OSError, AttributeError) as exc:
        parser.exit(1, f'render failed: {exc}\n')


if __name__ == '__main__':
    main()
