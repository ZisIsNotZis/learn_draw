# Blind read of panel.png

Image opened at native size (520 x 560 px). The image reader only opens paths
inside the workspace, so I copied the file into this directory; the copy is
byte-identical (10541 bytes, SHA-256 4e29b5b01d22d75d007c4faeb739de2c416849fd78d39ce87ae99db39701199f).
All positions below come from my own PNG decoder and colour probes
(`panel.png.py`, `probe*.py`). I cite the PNG palette colours because they are
the clearest way to say "which face of which block" in a shaded drawing.

The picture is a parallel/axonometric 3-D drawing: every block shows a darker
front face, a slightly lighter top face and a side face, all in flat colour. Five
visible solids are drawn against a plain light-grey background (rgb 229,235,236).

## 1. The pieces

**A. Dark teal frame, drawn as one continuous solid shaped like an upside-down U.**
- A horizontal top slab: its front face runs x 129-389, y ~28-131; the top face
  is a parallelogram abutting it above (boundary from x ~296 at y 49 out to
  x 362 at y 30), and the right side face is darkest (rgb 40,72,82, x 353-389).
- Two vertical legs hang from the slab. Left leg: front face x 129-199, y
  ~131-530. Right leg: front face x 320-351, y ~131-519, side face x 353-389.
- The slab and the legs have the same front-face colour (45,81,91 at the upper
  post, 49,85,95 lower) with only a faint lighter/darker seam at y ~130 where
  the slab's underside line crosses; they read as one piece, not bolted parts.
- The legs enclose an empty rectangular window (x ~201-318, y ~135-500) in which
  the background shows through.

**B. Light-grey horizontal bar.** Front face x 201-341, y ~255-301; top face a
parallelogram (x ~208-328 at y 258). It lies across the window at mid-height and
its front face is coplanar with the legs' front faces: at its left edge it is
flush on the left leg's face (x 200/201) and at its right end (x ~341) it meets
the right leg's front face (x 342-351, same shade as the leg side). So it is
drawn *in front of* the frame's front plane, spanning between the two legs.

**C. Small grey block, left, outside the left leg.** Front face x ~84-118,
y ~266-311; top face x 70-118, y ~266-280; lighter left face x 71-82. It is a
short stub projecting front-left from the outer side of the left leg, drawn
*in front of* the left gold plate (its silhouette covers a notch of the plate,
which is visible around it).

**D. Small grey block, right, outside the right leg (only partly drawn).** Top
face x 434-448, y ~245-251; front face x 434-449, y ~252-294. Its left edge is
hidden *behind* the right gold plate; it protrudes to the right of that plate.

**E. Gold plate, left.** A thin vertical slab: lighter front-face rectangle at
x ~88-136, y ~203-370, and a darker side face x 138-169 running the full height
y ~203-387; top edge is a shallow bevel. It stands *in front of* the left leg,
covering the leg between y ~203 and y ~387, and is centred on the bar's level.

**F. Gold plate, right.** Mirror of E: front rectangle x ~391-403, y ~192-372,
with a paler end face x 405-431 that narrows toward the bottom. It stands *in
front of* the right leg and covers the left part of block D.

Neither gold plate shows a hole, a hole centre, or any opening for a bar.
Nothing is drawn as threaded through anything: all contacts are drawn as one
solid's face lying flush against another's face or silhouettes overlapping.

## 2. Force pushing the horizontal bar along its length

The horizontal bar is B, running x 201 → 341.

- **Right end (x ≈ 341).** Nothing drawn there is in line to stop it. B ends
  flush on the right leg's front face. Beyond that front plane the right plate F
  (x 391-431) and grey block D (x 434-449) are at different depths and levels
  (D spans y 245-294, B spans y 255-301, and F/D sit behind/outside, not
  attached to B). There is no enlarged head, collar, pin or nut drawn at this
  end. So nothing stops the bar coming out the right end.
- **Left end (x ≈ 201).** B's left end sits flush on the left leg's front face.
  A small grey block C exists on the far side of that leg, but it is drawn as a
  separate stub outside the leg, in front of the gold plate, offset downward
  from B (C y 266-311 vs B y 255-301), and with no drawn connection to B through
  or around the leg. It does not read as a retaining head on the same shaft.
  So nothing is clearly drawn that stops the bar coming out the left end either;
  the left leg itself is the only body in the bar's plane there, and the bar is
  drawn in front of it, not visibly passing through it.

Plain answer: I cannot point to anything in the drawing that would stop the bar
coming out either end. There is no drawn stop, step, head, or shoulder on the
bar; it terminates at a leg face at both ends.

## 3. Least sure about

- Whether B, C and D are intended to be one bar passing through both legs. The
  drawing never shows the bar between C and B or between B and D (no bar line
  on the legs' outer faces, no hole), and C/B/D are not on a common centre line
  (C ≈ y 288, B ≈ y 278, D ≈ y 270). I cannot tell whether that offset is
  meaningful or a drafting inconsistency.
- What the gold plates are in 3-D. They are centred on the bar's height but are
  drawn flat against the legs' front faces, with no hole where a bar would pass
  or a bore axis through them; whether they are plates on the legs or collars on
  the bar is a guess either way.
- Depth is inferred purely from shading and silhouette overlap; the drawing has
  no hidden lines, so nothing inside the frame (holes, a bar inside the legs) is
  shown even if a real part would have it.
- The dark strip at x 342-351 beside the bar's right end has the right leg's side
  colour; I read it as the leg in front of/next to the bar, but I am not certain
  whether it is meant as the bar's end face.
- Whether the faint seam at y ~130 means the top slab is a separate member
  dropped onto the legs; the colours give no clear evidence either way.
