"""The two rearward counterexamples must fail for the far sleeve alone."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-24-rib"))
from section import measure
start = {"hipward":31, "swingback":34}[sys.argv[1]]
for turn in range(26,37):
    hits = measure(turn)["hits"]
    assert set(hits) == ({"A-left-sleeve"} if turn >= start else set()),(turn,hits)
