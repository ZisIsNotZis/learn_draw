# Blind read of frame.png

FACT — 55,732 bytes, sha256 `583db689c6b4060b755a2045227357593f3a8f3be1f990a19b291e334bd3ccf8`, 640x700 RGB; computed by me from `frame.png`.

## Scene
FACT — One long pale slab (cream `rgb(217,211,195)`, tan band `rgb(189,178,148)`, pale under-edge `rgb(206,200,185)`), pixels x46..462 y188..391, tilted ~50 px lower at the right (left tip x46,y212; right tip x462,y351).
FACT — Left person x45..160 y95..520, navy `rgb(58,70,80)`, on a raised dark platform (top y~460). Right person x300..410 y235..645, brown `rgb(71,57,47)`, on the lower floor (y~640). Background `rgb(93,98,92)`; darker grey `rgb(74,78,74)` under the right end. Posts at x~150, x~245, x~420 with pale caps at x174..190,y450 / x240..250,y548 / x404..434,y381..391.

## Q1 — What carries the weight
**Left — shoulder, with one steadying hand.**
FACT — Slab's left end crosses the shoulder/upper chest: coat outline x44,y190→x46,y222; slab underside x47,y225→x74,y226. Row y190 is navy x41..59 then slab from x62.
FACT — Slab tip protrudes below-left at x46..60,y212..227; background shows through a notch at x36..46,y228..245.
FACT — Near arm: navy, bent, x48,y230→x110,y280; hand skin `rgb(154,108,82)` bbox x113..126,y271..290.
FACT — Hand meets the slab's near LOWER edge with 1..2 px of outline between (x118: slab ends y271, skin starts y274; x124: y267→y272). No skin above the lower edge — fingers never wrap onto the top face.
GUESS — Weight is on shoulder/upper back; hand only steadies the near lip. Supporting, not gripping. Reads correctly.
FACT — No second hand drawn (searched x40..113,y225..300 and the whole body).

**Right — shoulder contact plus one hand under the edge; less legible.**
FACT — Rounded dark mass (shoulder/upper arm) x337..400, crest y340..346 at x344..360.
FACT — It DOES touch the slab: per column the slab's last row and shoulder's first row are adjacent — x346 y345→346, x350 y344→346, x354 y345→346, x360 y347→349. Separation 0..2 px = outline stroke only.
FACT — Shoulder is drawn in FRONT of the slab's lower half (dark pixels cut the tan band at y346, x345..356), so the slab rests against it while the bulk passes behind.
FACT — Near hand: skin `rgb(154,108,82)` x390..402,y375..399, thumb-and-fingers up-right, stopping at the under-edge (x399: slab ends y372, skin starts y376; 1..5 px stroke). Palm below the slab; fingers do not cross the edge.
FACT — A dark lump `rgb(61,49,40)`/`rgb(66,64,58)` sits ON the slab's top face at x378..396,y308..315, ~20 px right of and below the neck (x347..362,y275..310).
GUESS — That lump is the far hand/forearm over the top — the only thing on the upper face — but at 1:1 it reads as a knot or shadow, not a hand. Unclear enough that I cannot confirm the right figure has two hands on it.
GUESS — Right support is near shoulder + hand under the edge (supporting, not gripping).
FACT — No other hand visible (searched x300..410,y275..400).

## Q2 — Anything floating
FACT — RIGHT END IS UNSUPPORTED: x434..462,y351..391 is a bare rounded end; x434..462,y355..430 below it is flat grey `rgb(74,78,74)`. Nearest metal ends at x434 (pale bar x404..434,y381..391). ~28 px of overhang with only a painted shadow beneath.
FACT — Just inboard, x404..434,y376..383, the slab's underside sits 1..3 px above that bar's top edge — so the slab, not the person, seems to rest on the post there.
FACT — Left end x46..60,y212..227 is not floating (over the shoulder), though the tip juts into open background above the see-through notch x36..46,y228..245.
GUESS — The right end is what a stranger reads as unexplained: a free end over empty floor, no hand, no post.
Correction: my first pass claimed a 3..15 px gap under the right shoulder. That was my classifier counting the slab's outline rows as body; true separation is 0..2 px. The shoulder does contact it.

## To a friend
Two people carry a long pale padded bench across a bare, murky room — one standing up on a dark platform at the left, one down on the floor at the right, thin metal posts between them. The left one carries it over the shoulder and steadies the near edge with one hand. The right one takes the near edge from below, palm under it, and leans back with the bench pressing into their shoulder. Neither grip looks wrong at a glance. What looks wrong is the far right end: it runs out past everyone into empty floor and just hangs there over a shadow.

— I opened only `frame.png` and crops generated in this directory.
