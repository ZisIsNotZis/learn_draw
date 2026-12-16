"""One continuous folded ribbon, in the collar's own projected frame."""
import math

from ..parts.frames import SheetPart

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

    # Free tail leaves the knot under gravity, turning toward the wind.
    for label, t in (("knot", 0.), ("fall", .68), ("end", 1.)):
        angle = .15 + .71*t**4
        width = PINCH * (1 + .42*math.sin(math.pi*t))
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
    z = .54 + .14 * (index+t)/(len(values)-1)
    return (cx + unit*(x + side*dx + curl*side**2),
            height - cy - unit*(y + side*dy), z)


def build(left, right, height, front, back, ink):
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
    grid = tuple(grid)
    knot = grid[stations["knot"]][HALF_COLS]
    cloth = SheetPart(name=OWNER, intent="a single strip returning through two solid wings into a falling tie",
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
    return cloth, marks, stations
