"""Run every measurement in this slice and say whether the replay itself was valid.

usage: .venv/bin/python .scratch/4517-tiebreak-normal/measure_all.py

This script exists because an entry point that always exits 0 cannot tell a reader whether
their replay worked. Each step below is a separate process, and each step's exit code is
checked against the code this slice *designed* it to have:

  measure_gate.py      1   gate red on both delivered scenes -- before AND after (P5)
  measure_patch.py     1   N1/N2 controls red as designed; P1/P2/P3 fail for shape B alone
  measure_carrier.py   1   traversal order alone still moves the picture (the second carrier)
  measure_fix2.py      0   canonical bias + canonical traversal -> exactly 1 picture, 1 SVG
  measure_truth.py     0   the judge's noise floor; splits the difference into sliver vs area
  measure_gate2.py     0   the written gate is degenerate; the refined form has clean scenes
  measure_gate3.py     0   per-pair dump: geometry or instrument artifact
  measure_final.py     1   P5 unchanged AND N3 fails on all six clean scenes

Three things are checked per step, and each can fail on its own:

  1. exit code equals the designed one             -> else UNEXPECTED-EXIT
  2. the step printed its completion sentinel      -> else DID-NOT-RUN
  3. the step printed the numbers this slice cites -> else INVARIANT-BROKEN

(2) is the one that matters most. A step that raises (missing file, NameError, import error)
exits non-zero without printing the sentinel, so it can never be mistaken for "designed red".
Without it, a crashed measurement and a measurement whose verdict is red look identical --
which is how a broken run once hid behind "EXIT=1 ... by design".

Exit status: 0 iff every step ran, exited as designed, and printed its cited numbers; 1 otherwise;
2 for a deliberately partial run. The last line names the verdict in one sentence.
"""
import argparse
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]

SENTINEL = "@@STEP-COMPLETE@@"
SENTINEL_RE = re.compile(r"@@STEP-COMPLETE@@ (\w+) exit=(-?\d+)")
STEP_TIMEOUT_S = 900

STEPS = [
    {
        "name": "measure_gate",
        "expected": 1,
        "why": "gate red on both delivered scenes, before and after the patch (P5)",
        "must_print": [
            (r"pairs<2e-07:\s+134\b", "shipped keeper.yaml reads 134 below-tolerance pairs"),
            (r"pairs<2e-07:\s+107\b", "candidate keeper2.yaml reads 107 below-tolerance pairs"),
        ],
    },
    {
        "name": "measure_patch",
        "expected": 1,
        "why": "N1/N2 red as designed; P1/P2/P3 fail for shape B alone",
        "must_print": [
            (r"N1 RED as predicted", "the instrument still sees the disease on the shipped renderer"),
            (r"P1 FAIL-SECOND-CARRIER", "canonical bias alone does not collapse the classes"),
            (r"P2 shipped->canonical: 790 px differ, 767 of them OUTSIDE",
             "P2 fails on locality with the recorded 790 / 767 split"),
            (r"P3 vs independent judge R: shipped 645 px, canonical 715 px",
             "P3 fails against judge R with the recorded 645 / 715"),
            (r"step 4 per-part pixels moved:", "the per-part attribution actually ran"),
        ],
    },
    {
        "name": "measure_carrier",
        "expected": 1,
        "why": "traversal order alone still moves the picture: C2 is a second carrier",
        "must_print": [
            (r"C2 arms that moved the picture: 6", "all six non-identity arms moved pixels"),
            (r"reversed\s+picture vs identity:\s+92 px", "shipped reversed reads 92 px"),
            (r"reversed\s+picture vs identity:\s+112 px", "candidate reversed reads 112 px"),
        ],
    },
    {
        "name": "measure_fix2",
        "expected": 0,
        "why": "canonical bias + canonical traversal converge on one picture and one SVG byte",
        "must_print": [
            (r"mask classes=1\s+rgb classes=1\s+distinct SVG bytes=1",
             "both scenes read 1 class / 1 class / 1 byte", 2),
            (r"scenes still order-dependent: 0", "no scene is still order-dependent"),
        ],
    },
    {
        "name": "measure_truth",
        "expected": 0,
        "why": "readout: the judge's own noise floor and the sliver/area split",
        "must_print": [
            (r"silhouette difference: 77 px", "shipped judge noise floor is 77 px"),
            (r"silhouette difference: 148 px", "candidate judge noise floor is 148 px"),
            (r"gap fixed-shipped = \+98 px", "the shipped scene's gap is +98 px"),
        ],
    },
    {
        "name": "measure_gate2",
        "expected": 0,
        "why": "readout: the written gate is degenerate and the refined form has clean scenes",
        "must_print": [
            (r"gate as written is red on every scene tried: True",
             "the written gate never goes green"),
            (r"refined gate has at least one clean scene:\s+True",
             "the refined form does have clean scenes"),
        ],
    },
    {
        "name": "measure_gate3",
        "expected": 0,
        "why": "readout: per-pair dump separating geometry from instrument artifact",
        "must_print": [
            (r"planes parallel \(\|Δplane\| < 1e-12\): 14/134",
             "14 of the 134 pairs are exactly parallel planes"),
        ],
    },
    {
        "name": "measure_final",
        "expected": 1,
        "why": "P5 unchanged and N3 fails on all six clean scenes (a designed red)",
        "must_print": [
            (r"N3 FAIL: 0/6 clean scenes are bit-identical",
             "none of the six clean scenes is untouched"),
            (r"patched-vs-shipped: 220 px", "the largest N3 movement is 220 px"),
        ],
    },
]


def run_step(name):
    """Run one step, return (exit_code, combined_text, seconds)."""
    started = time.time()
    try:
        proc = subprocess.run([sys.executable, str(HERE / f"{name}.py")],
                              cwd=str(REPO), capture_output=True, text=True,
                              timeout=STEP_TIMEOUT_S)
        text = proc.stdout + ("\n" + proc.stderr if proc.stderr else "")
        return proc.returncode, text, time.time() - started
    except subprocess.TimeoutExpired as exc:
        out = exc.stdout or ""
        err = exc.stderr or ""
        if isinstance(out, bytes):
            out = out.decode("utf-8", "replace")
        if isinstance(err, bytes):
            err = err.decode("utf-8", "replace")
        return -9, out + "\n" + err + f"\n[TIMEOUT after {STEP_TIMEOUT_S}s]", time.time() - started
    except OSError as exc:
        return -1, f"[could not start: {exc}]", time.time() - started


def classify(step, code, text):
    """(verdict, detail lines). verdict is one of the four names printed in the table."""
    lines = []
    sentinel = SENTINEL_RE.search(text)
    if sentinel is None:
        lines.append("no completion sentinel: the step stopped before deciding anything "
                     "(crash, missing file, import error, timeout)")
        return "DID-NOT-RUN", lines
    if sentinel.group(1) != step["name"]:
        lines.append(f"sentinel names {sentinel.group(1)!r}, expected {step['name']!r}")
        return "DID-NOT-RUN", lines
    verdict = "AS-DESIGNED"
    if code != step["expected"]:
        lines.append(f"exit={code}, designed exit={step['expected']}")
        verdict = "UNEXPECTED-EXIT"
    for entry in step["must_print"]:
        pattern, label = entry[0], entry[1]
        want = entry[2] if len(entry) > 2 else 1
        found = len(re.findall(pattern, text))
        if found < want:
            lines.append(f"missing reading: {label} (found {found}, need {want})")
            verdict = "INVARIANT-BROKEN"
    return verdict, lines


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run the #4517 measurements and grade the run.")
    parser.add_argument("--steps", nargs="*", metavar="NAME",
                        help="run a subset; the run is then PARTIAL and never reports success")
    args = parser.parse_args(argv)

    selected = STEPS
    partial = False
    if args.steps:
        wanted = set(args.steps)
        unknown = wanted - {s["name"] for s in STEPS}
        if unknown:
            print(f"unknown step(s): {', '.join(sorted(unknown))}")
            return 2
        selected = [s for s in STEPS if s["name"] in wanted]
        partial = True

    rows = []
    for step in selected:
        print(f"\n{'#' * 78}\n# {step['name']}.py\n{'#' * 78}", flush=True)
        code, text, seconds = run_step(step["name"])
        body = [ln for ln in text.splitlines() if not ln.startswith(SENTINEL)]
        print("\n".join(body).rstrip())
        verdict, detail = classify(step, code, text)
        rows.append((step, code, verdict, detail, seconds))
        print(f"--> {step['name']}: exit={code} designed={step['expected']} "
              f"verdict={verdict} ({seconds:.1f}s)")
        for line in detail:
            print(f"    {line}")
        if verdict == "DID-NOT-RUN" and not text.strip():
            print("    (the step produced no output at all)")

    print(f"\n{'=' * 78}\nREPLAY TABLE\n{'=' * 78}")
    print(f"  {'step':16s} {'exit':>4s} {'design':>6s}  {'verdict':16s} what it means")
    for step, code, verdict, _detail, _s in rows:
        print(f"  {step['name']:16s} {code:4d} {step['expected']:6d}  {verdict:16s} {step['why']}")

    fatal = [r for r in rows if r[2] != "AS-DESIGNED"]
    designed_red = [r for r in rows if r[2] == "AS-DESIGNED" and r[1] != 0]
    green = [r for r in rows if r[2] == "AS-DESIGNED" and r[1] == 0]
    print(f"\n  steps run: {len(rows)}/{len(STEPS)}   "
          f"as designed: {len(rows) - len(fatal)} "
          f"({len(designed_red)} red by design, {len(green)} green)   problems: {len(fatal)}")

    if fatal:
        print(f"\n  {'=' * 74}")
        for step, code, verdict, detail, _s in fatal:
            print(f"  {verdict}: {step['name']}  (exit={code})")
            for line in detail:
                print(f"      {line}")
        print(f"  {'=' * 74}")
        for step, _code, verdict, _detail, _s in fatal:
            if verdict == "DID-NOT-RUN":
                print(f"\n  {step['name']} never reached a verdict, so nothing it would have "
                      f"measured is established by this run.")
        causes = sorted({r[2] for r in fatal})
        if causes == ["DID-NOT-RUN"]:
            print("\nREPLAY INVALID -- did-not-run: at least one step stopped before deciding "
                  "anything (crash, missing input, timeout).")
            print("这次复验无效：有步骤没跑到（崩溃、缺输入或超时），它本应测的东西一项也不成立。")
        elif causes == ["INVARIANT-BROKEN"]:
            print("\nREPLAY INVALID -- invariant-broken: every step ran, but this checkout does "
                  "not reproduce the numbers the slice publishes. Either the code moved or "
                  "the cited readings are wrong; the citation is not established here.")
            print("这次复验无效：步骤都跑到了，但本检出重现不出本片引用的数字——要么代码变了，"
                  "要么引用本身错了。")
        else:
            print(f"\nREPLAY INVALID -- {' + '.join(causes)}: see the per-step lines above.")
            print(f"这次复验无效：{' + '.join(causes)}，逐条原因见上。")
        return 1

    if partial:
        print(f"\nPARTIAL RUN -- {len(rows)}/{len(STEPS)} steps. This is a debugging aid, "
              f"not a verification.")
        print("本次是部分运行，不构成复验。")
        return 2

    print(f"\nREPLAY VALID -- {len(rows)}/{len(STEPS)} steps ran, {len(designed_red)} are red "
          f"by design, and every number this slice cites was reproduced.")
    print("本次复验有效：8 步全部跑到，4 步按设计为红，README 引用的数字逐位重现。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
