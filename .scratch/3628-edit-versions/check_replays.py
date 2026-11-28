"""Run both public editor replays in fresh directories; report the decisive lines."""
import concurrent.futures
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]


def replay(name, work):
    run = subprocess.run([sys.executable, '-B', str(ROOT / '.scratch' / name / 'replay.py'), str(work)],
                         cwd=ROOT, text=True, capture_output=True, timeout=180)
    print(f'== {name}: exit {run.returncode}')
    print('\n'.join(run.stdout.splitlines()[-10:]))
    if run.returncode:
        print(run.stderr)
    return run.returncode


def main():
    with TemporaryDirectory(prefix='.check-', dir=Path(__file__).resolve().parent) as temp:
        with concurrent.futures.ThreadPoolExecutor(2) as pool:
            futures = {name: pool.submit(replay, name, Path(temp) / name)
                       for name in ('3586-edit', '3609-pond-edit')}
            statuses = [future.result() for future in futures.values()]
    print('RESULT:', 'PASS' if not any(statuses) else 'FAIL')
    return any(statuses)


if __name__ == '__main__':
    raise SystemExit(main())
