#!/usr/bin/env python3
"""Rasterize reference.svg at native size with local librsvg and Cairo."""
import ctypes as C
from pathlib import Path
import sys

P = C.c_void_p
I = C.c_int


def bind(lib, name, result, *args):
    fn = getattr(lib, name)
    fn.restype, fn.argtypes = result, args
    return fn


class Rect(C.Structure):
    _fields_ = [(name, C.c_double) for name in ('x', 'y', 'width', 'height')]


def main():
    cairo = C.CDLL('libcairo.so.2')
    rsvg = C.CDLL('librsvg-2.so.2')
    gobject = C.CDLL('libgobject-2.0.so.0')
    glib = C.CDLL('libglib-2.0.so.0')
    source = Path(__file__).with_name('reference.svg')
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else source.with_suffix('.png')
    error = P()
    handle = bind(rsvg, 'rsvg_handle_new_from_file', P, C.c_char_p, C.POINTER(P))(
        bytes(source), C.byref(error)
    )
    if not handle:
        if error:
            bind(glib, 'g_error_free', None, P)(error)
        raise RuntimeError('Could not read the SVG')

    width, height = 800, 600
    surface = bind(cairo, 'cairo_image_surface_create', P, I, I, I)(0, width, height)
    ctx = bind(cairo, 'cairo_create', P, P)(surface)
    try:
        bounds = Rect(0, 0, width, height)
        if not bind(rsvg, 'rsvg_handle_render_document', I, P, P, C.POINTER(Rect), C.POINTER(P))(
            handle, ctx, C.byref(bounds), C.byref(error)
        ):
            if error:
                bind(glib, 'g_error_free', None, P)(error)
            raise RuntimeError('Could not render the SVG')
        status = bind(cairo, 'cairo_surface_write_to_png', I, P, C.c_char_p)(surface, bytes(output))
        if status:
            raise RuntimeError(f'PNG write failed (Cairo status {status})')
    finally:
        bind(cairo, 'cairo_destroy', None, P)(ctx)
        bind(cairo, 'cairo_surface_destroy', None, P)(surface)
        bind(gobject, 'g_object_unref', None, P)(handle)


if __name__ == '__main__':
    main()
