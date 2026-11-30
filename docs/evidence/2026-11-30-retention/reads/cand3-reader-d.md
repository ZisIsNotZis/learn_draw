# Reading of /var/tmp/fig-0917/panel.png

Image opened at native size: 520 x 560 px, RGB, no anti-alias smoothing beyond
1-px edges. View is an isometric-ish axonometric looking slightly down and from
the left-front; faces have three shades (front, top, right-side).

## 1. What pieces make up the connection

Measured bounding boxes are from my own pixel scan (`pngload.py`, `runs.py`,
`faces.py` in this directory).

- **Frame — a closed rectangular "picture frame" (teal, dark slate).**
  Two vertical posts, each a long thin rectangular box: left post x 129–199,
  right post x 320–390, both running from y ≈ 28 down to y ≈ 531, with a small
  6-px top face at the very top. They are joined at the top by a horizontal
  rail (y ≈ 28–130) spanning the full width, whose front face and top face are
  drawn. The inner opening is roughly x 200–319, y 131–531 — empty background.
  The top rail sits **on/behind** the tops of the two posts; its right end stops
  just behind the right post. There is no bottom rail: the posts are open-ended
  at the bottom and are cut off by nothing, they simply end at y≈531.

- **One horizontal bar (light grey).** A long thin rectangular prism, front face
  x 200–342, y 266–307, with a visible light top face. It lies **horizontally
  across the opening**, at mid height, spanning from the inner face of the left
  post to beyond the inner face of the right post. Its left end appears to
  emerge from / be stopped at the left post's inner side (x = 200, the post's
  front-face right edge). Its **right end is drawn passing behind the teal
  right post**: the bar's front face is visible up to x = 342 and then the teal
  post paint resumes (x 343–390) on top of it, and the bar's front face
  reappears on the far side (x 432–448). So the right post is drawn **in front
  of** the bar; the left post is drawn **behind** the clamp assembly described
  next.

- **Two gold plates, one per post (mustard/gold), like thick square washers.**
  Left: x 88–169, y 202–387; a tall rectangular slab with front face
  + light top face + a darker right-side face at x ≈ 152–169. Right: x 391–431,
  y 192–372, same form but narrower on screen. Each plate is drawn **in front
  of** its post (the gold covers the teal where they overlap: on the left,
  teal is visible only from x 171–199, i.e. to the right of the plate; on the
  right, the plate sits over the post's right). The plates extend well above
  and below the bar on both sides — they are much taller than the bar is thick.

- **Two small grey blocks ("nubs"/studs), one per plate, on the outer side.**
  Left: x 71–118, y 267–314 — a near-cube with front face and light top face,
  drawn **in front of** the left gold plate, glued to the plate's outer face,
  its height matching the bar's band. Right: x 432–448, y 252–294 — same idea
  but smaller on screen, drawn **in front of** the right gold plate (it covers
  gold at x 432–441, y 252–256) and also in front of the grey bar segment that
  is on that same plane.

- **Not present:** no nuts, bolts, threads, rivets, weld marks, holes, section
  hatching, centre-lines or dimension lines. The bar is drawn solid, not
  hatched, so it is not a sectioned view.

## 2. Push the bar along its own length — does anything stop it at an end?

The bar runs left–right. Taking the two ends:

- **Pushed toward the LEFT end** (bar translated in −x, out to the left, past the
  left post at x = 129–199): **Yes, something is drawn in the way.** The left
  gold plate occupies x 88–169 across the bar's height band (y 202–387), so a
  solid body crosses the bar's path on the left. Specifically the plate's
  **outer (left) face at x ≈ 119–169, i.e. the plate body, between x 119 and
  x 199 (the post)**, stands between the bar's left end and free air at x < 88.
  It would resist leftward motion of the bar. But note two things I can see and
  cannot resolve: (a) the bar's left end is drawn at x = 200 exactly where the
  post's front face ends, and the visible grey ends there — the drawing does
  not show the bar continuing through/into or stopping against any face inside
  the plate; and (b) the grey block at x 71–118, which is the only piece clearly
  on the far (outer) side of that plate, is **not touching the bar** — it sits
  on the plate's face, offset, and the bar never reaches it in the drawing.

- **Pushed toward the RIGHT end** (bar translated in +x, out to the right, past
  the right post at x 320–390): **No, nothing is drawn stopping it.** The bar
  is the nearest-looking grey band on that side only up to x = 342; beyond that
  it is hidden by the teal post (post drawn in front). The right gold plate
  (x 391–431) and the right grey block (x 432–448) are drawn on the far side of
  that post, and **the bar's grey band does not reach either of them** — there is
  a gap: the bar's front face stops at x = 342, teal from 343–390, gold from
  391–431. The small grey shape at x 432–448 is the block, at y 252–294, and I
  cannot see it touching the bar. So on the right there is **no abutment,
  collar, pin, head or flange drawn against the bar's end**.

Stated plainly: a drawing-level stop exists at the **left** end (the gold
plate mass crossing the bar's line, hence resists motion to the left / −x). At
the **right** end I see nothing that resists the bar sliding out to the right
(+x); the pieces on that side are separated from the bar by the post and by
drawn gaps. I am not claiming the assembly would behave this way in reality —
only that this is what is drawn. Also, the drawing is internally inconsistent
about the bar's extent: it is hidden behind the right post on that side but is
not hidden by anything on the left, so its two ends are not drawn the same way.

## 3. What I am least sure about

- **Whether the right plate/block is meant to be on the bar's axis or offset.**
  The right grey block is drawn smaller (17 x 43 px) than the left one
  (48 x 48 px) and sits ~12 px higher. That could be perspective (further
  away) or could be a genuinely smaller/offset piece. I cannot tell from one
  view, and I will not guess.
- **How the bar's left end terminates.** It stops exactly at the left post's
  front-face edge. That could be the bar ending at the post's inner face, or
  the post being drawn in front of the bar (as on the right) — the two are
  visually indistinguishable at that edge because the colours simply abut.
  This matters for question 2, which is why I flag it rather than pick one.
- **Depth ordering of plate vs. bar on the left.** The plate (x 88–169) and the
  bar (starting x 200) never overlap on screen, so I cannot see whether the
  plate has a hole the bar sits in, or the bar merely stops short of it. The
  shading shows the plate's front and side faces only; no hole is drawn.
- **Frame top.** The top rail's joins to the posts are drawn as flat butt
  edges with a light top face stepping down — it is not clear whether the rail
  passes behind the posts or sits on top of them.
