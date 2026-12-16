"""Revolve the brim and crown about the same tilted axis."""
from math import cos, sin, pi, radians, sqrt

from ..parts.frames import SheetPart

COUNT = 80


def build(center, radius, angle, tilt, height, colors):
    underside, binding, felt, rose, ink = colors
    a = radians(angle)
    foreshorten = cos(radians(tilt))
    rise = sin(radians(tilt))
    opening = .45*radius
    thickness = .046*radius

    def project(u, v, h):
        # v recedes into the scene. h is normal to the brim, away from the viewer.
        y = foreshorten*v - rise*h
        z = -rise*v - foreshorten*h
        return (center[0] + cos(a)*u - sin(a)*y,
                height-center[1] - sin(a)*u - cos(a)*y,
                .166 + .00055*z)

    def ring(r, h):
        points = tuple(project(r*cos(2*pi*i/COUNT), r*sin(2*pi*i/COUNT), h)
                       for i in range(COUNT))
        return points + points[:1]

    parts, marks = {}, []

    def panel(name, intent, grid, color):
        parts[name] = SheetPart(name=name, intent=intent, grid=grid,
                                front_fill=color, back_fill=color)

    inner, outer = ring(opening, 0), ring(radius, 0)
    high, seat = ring(radius, thickness), ring(opening, thickness)
    panel("A-hat-brim-under", "teal underside around the head opening", (inner, outer), underside)
    panel("A-hat-binding", "outer welt joining the brim faces", (outer, high), binding)
    panel("A-hat-brim-top", "upper felt meeting the crown", (high, seat), binding)
    panel("A-hat-band", "inner sweatband between head opening and crown", (seat, inner), felt)
    # Sample a rounded crown on the seat ring. Its final row converges at one pole.
    cap = [seat]
    for j in range(1, 11):
        theta = pi*j/20
        cap.append(ring(opening*cos(theta), thickness + .465*radius*sin(theta)))
    panel("A-hat-crown", "rounded crown rising from the inner seam", tuple(cap), felt)
    for edge, owner, label in ((outer, "A-hat-brim-under", "lower"),
                               (high, "A-hat-brim-top", "upper")):
        marks.append(("A-hat-"+label+"-rim", owner, "hat_edge", edge, ink))

    def rosette(name, index, level, size):
        # Gather the base at one vertex on the crown. Scallops spread
        # tangentially, curling out from the crown as the cloth rises.
        phase = 2*pi*index/COUNT
        root = cap[level][index]
        elevation = pi*level/20
        base_height = thickness + .465*radius*sin(elevation)
        base_radius = opening*cos(elevation)
        rows = [(root,)*25]
        for j in range(1, 6):
            t = j/5
            row = []
            for k in range(25):
                s = k/12-1
                scallop = 1 + .095*cos(3*pi*s)
                h = size*t*scallop*(1-.37*s*s)
                lateral = size*s*sqrt(t)*.65
                radial = base_radius + size*t*(.6+.16*s*s)
                row.append(project(radial*cos(phase)-lateral*sin(phase),
                                   radial*sin(phase)+lateral*cos(phase), base_height+h))
            rows.append(tuple(row))
        panel(name, "gathered rose cloth pinned to the crown", tuple(rows), rose)

    rosette("A-hat-puff-top", 44, 2, .18*radius)
    rosette("A-hat-puff-right", 68, 2, .19*radius)
    return parts, marks
