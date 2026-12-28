# Swivel · 28 December · structural study

[Reach](../2026-12-28-reach/README.md) fixed lengths **in projection**.
Its outward elbow moved 79 units away from Fan. Can the same hand route
support both elbow readings without stretching either bone?

Run `bash docs/evidence/2026-12-28-swivel/probe.sh DIR` on the fan subdirectory
of a [Fan replay](../2026-12-27-fan/README.md). Apply swivel.patch directly
to Fan, not on top of Reach. No teacher, new plate, score or promotion.
The control retains its .433 / 27.4 alarms.

## Construction

Assume an orthographic local rig with one canvas height per depth unit.
This is a convention for this arm, not a recovered camera calibration.
Place the shoulder centre one arm radius behind the sleeve surface and
the wrist behind the thigh on the Reach support. With chest radius r,
intersect spheres of radii 2.17r and 1.40r at the two joints. For joint
separation d the elbow circle sits (upper² − lower² + d²)/(2d) along the
axis. Its perpendicular basis points outward in the page and away from
the viewer. Rotate from outward toward receding. Follow the resulting
arm slope through the cuff. The sleeve generator averages seam depths
so supply the midpoint depth for both origins before alignment.

The initial 27 cases had six crossings with the far waist wing, all at
90° with knee lift 24 or 48, around y646–686. Let the soft wing yield
in depth as the elbow recedes, easing from zero at the knot to full
displacement halfway out. This is a prescribed cloth response.

## Evidence and decision

At chest yaw 31° without lift, visible areas after depth, before ink or light.
The second number in each pair is the full projected area.

|arm|elbow x,y|puff|cuff|forearm including exposed upper arm|
|---|---|---|---|---|
|Fan|601,645|3044/7156|660/671|1993/5223|
|0°|538,653|4212/7508|671/671|3370/4942|
|45°|559,644|3436/7003|671/671|2628/4901|
|75°|589,645|2600/6736|561/671|1828/4797|
|90°|606,647|2160/6697|328/671|1574/4780|

The closest elbow projection conceals half the binding. Keep a slight
outward bend (75°) for the copy candidate so the sleeve exit remains
exposed. Keep 0° as a distinct action contrast. Areas document the
tradeoff and cannot establish what a reader sees.

All four swivels at turns 26/31/36° and knee lifts 0/24/48 passed.
Both widths (standard and +20%) preserve centreline, mesh winding and
cuff offset. At standard width the emitted centreline follows the
spatial links, endpoints remain fixed across swivel, and neither arm
crosses another part in tested triangle interiors. No continuous proof,
self-collision guarantee, or hidden hand contact claim. The depth scale
and pose are hypotheses. Next pair the rig with seated attention and
test the whole figure against Fan before changing any art baseline.
