"""Run every measurement in this slice, printing each step's exit code.

usage: .venv/bin/python .scratch/4517-tiebreak-normal/measure_all.py

Expected exit codes (see RESULT.md section 7):
  measure_gate.py      1   gate red on both delivered scenes -- before AND after (P5)
  measure_patch.py     1   N1/N2/N3 controls red as designed; P1/P2/P3 fail for shape B alone
  measure_carrier.py   1   traversal order alone still moves the picture (the second carrier)
  measure_fix2.py      0   canonical bias + canonical traversal -> exactly 1 picture, 1 SVG
  measure_truth.py     0   the judge's noise floor; splits the difference into sliver vs area
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = ["measure_gate", "measure_patch", "measure_carrier", "measure_fix2",
         "measure_truth", "measure_gate2", "measure_gate3", "measure_final"]


def main():
    codes = {}
    for step in STEPS:
        print(f"\n{'#' * 78}\n# {step}.py\n{'#' * 78}", flush=True)
        proc = subprocess.run([sys.executable, str(HERE / f"{step}.py")],
                              cwd=str(HERE.parents[1]))
        codes[step] = proc.returncode
    print(f"\n{'=' * 78}\nEXIT CODES\n{'=' * 78}")
    for step, code in codes.items():
        print(f"  {step:22s} EXIT={code}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
