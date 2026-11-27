# Editor's note on the read above

`READ.md` is shipped verbatim, as every reader report in this directory is. One claim in it does not
survive a pixel check, and it is corrected here rather than edited out of the report, so the archive
keeps the reader's actual words and the record keeps the measurement.

**The claim.** FACT 4b says the pad "appears above-left (x354–412 at y385) and again below-right (pale at
x≈490–500, y≈390)".

**What the PNG says.** The rectangle x480–505, y375–400 is 676 px of exactly one colour, the background
(93,98,92). From x458 rightwards, rows 385 and 390 contain no pad colour at all. The pad's pale tones stop
at x462 — the drawn end of the load — and nothing of it exists at x490.

**What is true in the same region, and why the finding survives.** B's hand is at skin x394–426,
y357–384. Per column, the pad's lit face runs above it (y348–355 at x404–424) and its darker side band
runs below it (y383–390 at x412–432). So the hand *is* between two pieces of one continuous pad — the
observation is right, the right-hand coordinate is 60–80 px too far right and lands in the wall.

**Consequence for how the claim is used.** The sentence "geometry inconsistent with one continuous pad"
is withdrawn: the two pale pieces are the same pad, above and below the hand, exactly what a hand in front
of an edge looks like. The finding that a reader cannot see a *grip* there is untouched — the hand covers
the end cap and shows no digits, which is the complaint every reader of every revision has made.

Reproduce: `.venv/bin/python probes/band_below.py evidence/r13` (the band, per column) and a colour dump
of x480–505, y375–400 (one colour).
