"""Local SVG-to-PNG bridge (system librsvg + cairo; no Python packages)."""
from ctypes import CDLL, POINTER, Structure, byref, c_char_p, c_double, c_int, c_size_t, c_void_p
from ctypes.util import find_library


class Rectangle(Structure):
    _fields_ = [(key, c_double) for key in ('x', 'y', 'width', 'height')]


def png(svg, dest, width, height):
    def bind(lib, name, returns, *arguments):
        f = getattr(lib, name)
        f.restype, f.argtypes = returns, arguments
        return f

    cairo, rsvg, gobj = (CDLL(find_library(n)) for n in ('cairo', 'rsvg-2', 'gobject-2.0'))
    handle = bind(rsvg, 'rsvg_handle_new_from_data', c_void_p, c_char_p, c_size_t, c_void_p)(svg, len(svg), None)
    if not handle:
        raise RuntimeError('could not parse SVG')
    surface = bind(cairo, 'cairo_image_surface_create', c_void_p, c_int, c_int, c_int)(0, width, height)
    cr = bind(cairo, 'cairo_create', c_void_p, c_void_p)(surface)
    try:
        render = bind(rsvg, 'rsvg_handle_render_document', c_int, c_void_p, c_void_p, POINTER(Rectangle), c_void_p)
        if not render(handle, cr, byref(Rectangle(0, 0, width, height)), None):
            raise RuntimeError('could not render SVG')
        if bind(cairo, 'cairo_surface_write_to_png', c_int, c_void_p, c_char_p)(surface, bytes(dest)):
            raise RuntimeError('could not write PNG')
    finally:
        bind(cairo, 'cairo_destroy', None, c_void_p)(cr)
        bind(cairo, 'cairo_surface_destroy', None, c_void_p)(surface)
        bind(gobj, 'g_object_unref', None, c_void_p)(handle)
