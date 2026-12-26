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
    # A fuller felt shoulder rises from the unchanged seat ring.
    dome = .505*radius
    power = .74
    cap = [seat]
    for j in range(1, 11):
        theta = pi*j/20
        cap.append(ring(opening*max(0.,cos(theta))**power if j<10 else 0., thickness + dome*sin(theta)))
    panel("A-hat-crown", "rounded crown rising from the inner seam", tuple(cap), felt)
    for edge, owner, label in ((outer, "A-hat-brim-under", "lower"),
                               (high, "A-hat-brim-top", "upper")):
        marks.append(("A-hat-"+label+"-rim", owner, "hat_edge", edge, ink))

    def rosette(name,index,level,size):
        # A gathered fabric puff rises along the crown normal. The tangent
        # ring at its base touches the felt at exactly the fastening point.
        phase = 2*pi*index/COUNT
        theta = pi*level/20
        root = cap[level][index]
        rho = opening*cos(theta)**power
        altitude = thickness + dome*sin(theta)
        dr = -opening*power*sin(theta)*cos(theta)**(power-1)
        dh = dome*cos(theta)
        length = sqrt(dr*dr+dh*dh)
        nr,nh = dh/length,-dr/length
        rows = [(root,)*33]
        for j in range(1,13):
            t = pi*j/12
            section = []
            for k in range(32):
                phi = 2*pi*k/32
                folds = 1 + .085*cos(4*phi)*sin(t)
                along = size*(1-cos(t))*.7
                around = size*sin(t)*cos(phi)*folds
                across = size*sin(t)*sin(phi)*folds*.84
                radial = rho + along*nr-across*nh
                h = altitude + along*nh+across*nr
                section.append(project(radial*cos(phase)-around*sin(phase),
                                       radial*sin(phase)+around*cos(phase),h))
            rows.append(tuple(section+section[:1]) if j < 12 else (section[0],)*33)
        panel(name,"rounded cloth gathered into a single crown fastening",tuple(rows),rose)

    rosette("A-hat-puff-top",41,3,.122*radius)
    rosette("A-hat-puff-right",68,3,.133*radius)
    return parts, marks
