# Seven frames from the working set, and what each one cost

The full working set was 94 screenshots; these seven are the ones that changed the method. Every frame
here was rendered by `build.py`'s ancestors from the same code lineage, and each is the state *before*
the fix it is named for.

| frame | what it is | what it taught |
|---|---|---|
| `r2.png` | the first build with a correct camera cull | Every up-facing plane (floor, seat top, machine bed) had been culled and the figure floated in the sky: the cull must be derived from the projection, not copied from a baseline whose plates were all boxes. |
| `c0.png` | first cel-pipeline build | The scene reads as a room with a seated person in it, which the lofts (r0–r5) never did. Left here as the moment the method changed. |
| `c27.png` | fills visible for the first time | The ink backing was emitted **nearer** than the fill, so every mass showed as its line colour (probe: the whole apron read `34,49,52` at seven points). One line's sign. |
| `c42.png` | clean rewrite after splice damage | Repeated partial edits had corrupted `figure.py`; rewriting the file whole was faster and safer than another splice. Worth remembering as a cost of file-level editing under pressure. |
| `c54.png` | read by the supervisor as "sitting, both shoes on different supports" | This is the frame that got the honest critique that moved the work: the seat and feet read, the **action** did not. |
| `d5.png` | first threading pose | Two hands at the same height merged into one mitten; the thread at 0.42 cm half-width was a plank. Both were fixed by measuring, not by taste. |
| `d8.png` | the delivered pose's immediate predecessor | The thread was cut in two by the near sleeve because its depth number fell behind the arm's. Depth is a physical relation, and a wrong one is visible. |
