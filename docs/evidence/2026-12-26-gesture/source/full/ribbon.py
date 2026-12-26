"""One continuous folded ribbon, in the collar's own projected frame."""
import math

from ..parts.frames import SheetPart, two_sided_fill

OWNER = "A-bow-ribbon"
STEPS = 12
HALF_COLS = 2


PINCH = .19
REACH = 1.04
DROP = 1.76


def sections():
    """Generate centre, half-width direction and rolled edge in shoulder units."""
    # Long tail blown sideways. Width follows the projection of the cloth
    # as it turns into the wind and the free corner flutters up.
    length = 3.5 * REACH
    for label, fraction in (("tip", 1.), ("lift", .62), ("sag", .36)):
        x = -length * fraction
        wave = math.sin(2 * math.pi * fraction)
        y = PINCH + fraction * (DROP-PINCH) + .39 * wave
        angle = .74 * fraction**3
        width = PINCH * (1 + .23 * wave)
        yield label, (x, y, -width*math.sin(angle), -width*math.cos(angle), 0.)

    # First return meets both collar leaves at its top edge. The wings
    # open out from this pinch and roll back in depth, not around a flat U.
    yield "root", (0., PINCH, 0., -PINCH, 0.)
    for side, label in ((-1, "left"), (1, "right")):
        reach = REACH * (1 + side*.065)
        flare = REACH * .51
        tilt = PINCH * .6
        yield label, (side*reach, tilt*(1+side*.5), tilt, -flare, -side*tilt)
        if side < 0:
            yield "cross", (0., 0., PINCH/5, -PINCH, 0.)

    # The top wrap rolls the width vector from vertical to horizontal.
    for label, step in (("tuck", 1), ("wrap", 3)):
        angle = math.pi * step/6
        yield label, (0., -PINCH*(1 + math.sin(angle)),
                      PINCH*math.sin(angle), -PINCH*math.cos(angle), 0.)

    # The wide face of the cinch rolls inward at its lower lip. The free
    # tail comes forward through a narrower throat, leaving the lip exposed.
    yield "barrel", (-PINCH*.25, 0., PINCH*1.33, PINCH*.12, .035)
    yield "lip", (-PINCH*.44, PINCH*1.43, PINCH*1.18, PINCH*.16, .035)
    # Free tail leaves the knot under gravity, turning toward the wind.
    for label, t in (("knot", 0.), ("fall", .68), ("end", 1.)):
        # The outer corner leads the fall as the cloth rolls over.
        angle = .15 - .64*t**4
        width = PINCH * (1 + .42*math.sin(math.pi*t))
        if label == "knot":
            width *= .64
        yield label, (-PINCH/2 - REACH*t**3, PINCH + t*(DROP-PINCH),
                      width*math.cos(angle), width*math.sin(angle), 0.)


def profile(values, index, t):
    """Cubic Hermite segments share one centred derivative at every join."""
    a, b = values[index:index+2]
    before, after = values[max(0, index-1)], values[min(index+2, len(values)-1)]
    f = t*t*(3-2*t)
    return tuple(x*(1-f) + y*f + .5*t*(1-t)*((1-t)*(y-p) - t*(q-x))
                 for p, x, y, q in zip(before, a, b, after))


def sample(frame, values, index, t, side):
    # Depth increases along the length. Each section lies in its own depth plane.
    cx, cy, unit, height = frame
    x, y, dx, dy, curl = profile(values, index, t)
    # Subdivide only the original wrap-to-knot depth interval. Preserve
    # the depth of the pin, the two wings and both ends of the ribbon.
    names = tuple(name for name, _ in sections())
    start, end = names.index("wrap"), names.index("knot")
    along = index+t
    extra = end-start-1
    fraction = min(1., max(0., (along-start)/(end-start)))
    z = .54 + .14 * (along-extra*fraction)/(len(values)-1-extra)
    # Gather each wing at its throat and let the outer fold stand up
    # at the pin. Let the loop hang below the collar roll.
    for turn, hand in (("left", -1), ("right", 1)):
        distance = abs(along-names.index(turn))
        if distance < 1:
            spread = math.cos(math.pi*distance/2)**2
            y -= PINCH*spread*(.18-.14*hand)
            dy *= 1+.18*spread+.55*math.sin(math.pi*distance)**2
            x += hand*PINCH*spread*(side**2-.35)
            # The inner layer climbs ahead of the return, exposing a lip.
            if along < names.index(turn):
                y -= .42*PINCH*math.sin(math.pi*distance)**2
    # Open the long tail into the wind above the shoulder. Lift
    # the crest more than the hanging pocket or the swallowtail.
    if along < names.index("root"):
        u = 1-along/names.index("root")
        x -= PINCH*u
        y -= PINCH*(u+1.6*math.sin(math.pi*u)**2)
    # The descending tail trails behind the first, then drops past
    # the cuff. Ease the pull in from zero at the knot.
    if along > names.index("knot"):
        u = (along-names.index("knot"))/(names.index("end")-names.index("knot"))
        # Catch the wind at the throat, then let the free end hang.
        x -= REACH*(u*u + 1.85*u*u*(1-u) - .32*u**4)
        y += 3*PINCH*u**3
    # Wind turns the long tail at its crest. Gravity rolls the short
    # one beyond its fall. Both half-turns leave the tied section fixed.
    for station, direction in (("lift",-1),("fall",1)):
        progress = min(1.,max(0.,.5+direction*(along-names.index(station))*.75))
        if progress:
            angle = math.pi*progress**2*(3-2*progress)
            c,s = math.cos(angle),math.sin(angle)
            dx,dy = c*dx-s*dy,s*dx+c*dy
    return (cx + unit*(x + side*dx + curl*side**2),
            height - cy - unit*(y + side*dy), z)


class FacedRibbon(SheetPart):
    """Blue facing sewn to the backs of both free ends, rose on the loops."""
    def faces(self):
        faces = super().faces()
        names = [name for name,_ in sections()]
        stride = STEPS * 2 * (len(self.grid[0])-1)
        # Material boundaries follow the two ends of the tied section.
        # Projected winding still decides which side the viewer sees.
        for start,end in (("tip","root"),("knot","end")):
            for i in range(names.index(start)*stride,names.index(end)*stride):
                tri,_,owner = faces[i]
                color = two_sided_fill(*tri,self.front_fill,"#516b9c")
                faces[i] = tri,color,owner
        return faces


def build(left, right, height, front, back, ink, crease_ink=None):
    # Tie at the bisector between the throat and the lower sailor-collar points.
    unit = math.dist(left[1], right[1]) / 2
    cx = (left[-1][0] + right[-1][0]) / 2
    cy = (left[-1][1] + right[-1][1])/2 + unit * .54
    frame = cx, cy, unit, height
    names, values = zip(*sections())
    stations = {name: i*STEPS for i, name in enumerate(names)}
    grid = []
    for i in range(len(values)-1):
        for j in range(int(i > 0), STEPS+1):
            grid.append(tuple(sample(frame, values, i, j/STEPS, k/HALF_COLS)
                              for k in range(-HALF_COLS, HALF_COLS+1)))
    # Shear the free ends into swallowtails. Each tip keeps both corners.
    # Carry the notch inward along the normal to the terminal cross-section
    # and ease the offset away before the cloth begins to twist.
    for tip,step in ((0,1),(len(grid)-1,-1)):
        a,b = grid[tip][0],grid[tip][-1]
        nx,ny = b[1]-a[1],a[0]-b[0]
        mid = grid[tip][HALF_COLS]
        inner = grid[tip+step][HALF_COLS]
        if nx*(inner[0]-mid[0])+ny*(inner[1]-mid[1]) < 0:
            nx,ny = -nx,-ny
        count = STEPS//3
        for i in range(count):
            k = tip+step*i
            depth = .32*(1-i/count)
            def cut(j,p):
                amount = depth*(1-abs(j/HALF_COLS-1))
                return p[0]+amount*nx,p[1]+amount*ny,p[2]
            grid[k] = tuple(cut(j,p) for j,p in enumerate(grid[k]))
    grid = tuple(grid)
    knot = grid[stations["knot"]][HALF_COLS]
    cloth = FacedRibbon(name=OWNER, intent="a single strip returning through two solid wings into a falling tie",
                      front_fill=front, back_fill=back, grid=grid,
                      anchors={"knot": (knot, (1., 0.)),
                               "pin": (grid[stations["root"]][-1], (1., 0.))})
    # Sewn edges follow the mesh rails. Only the depth test breaks these lines.
    marks = [(f"A-bow-selvedge-{label}", OWNER, "contact",
              tuple(row[col] for row in grid), ink)
             for label, col in (("upper", 0), ("lower", -1))]
    # Turn creases follow the two folded sections, not every projected mesh edge.
    for label in ("left", "right"):
        marks.append((f"A-bow-{label}-turn", OWNER, "free_edge", grid[stations[label]], ink))
    # Two gathering creases run out of the cinch along each returning
    # half of the strip. The upper pleat releases before the lower one.
    for wing in ("left", "right"):
        throat = stations[wing]+STEPS
        for sign, edge in ((1, "high"), (-1, "low")):
            length = round(STEPS*(.58 if sign > 0 else .75))
            rail = tuple(row[HALF_COLS+sign] for row in grid[throat-length:throat+1])
            marks.append((f"A-bow-gather-{wing}-{edge}", OWNER, "fold_edge",
                          rail, crease_ink or ink))
    # The entering and departing edges of the cinch separate it from the tails.
    for label in ("wrap", "knot"):
        marks.append((f"A-bow-{label}-crease", OWNER, "contact", grid[stations[label]], ink))
    return cloth, marks, stations
