import os
import subprocess
import sys
from pathlib import Path

ENTRY = Path("/output/entry.txt")
HERE = Path(__file__).parent


def run_main():
    env = dict(os.environ)
    env["PYTHONPATH"] = str(HERE)
    proc = subprocess.run(
        [sys.executable, str(HERE / "main.py")],
        capture_output=True,
        text=True,
        env=env,
        timeout=30,
    )
    assert proc.returncode == 0, proc.stderr
    return proc


def test_writes_one_line_within_gate():
    if ENTRY.parent.exists():
        ENTRY.unlink(missing_ok=True)
    run_main()
    raw = ENTRY.read_bytes()
    text = raw.decode("utf-8")
    line = text.rstrip("\n")
    assert "\n" not in line
    assert 1 <= len(line) <= 140
    assert line.strip()
    assert "small refactor" in line.lower() or "refactor" in line.lower()
    assert "214" in line
    print(f"chars={len(line)} bytes={len(line.encode('utf-8'))} rawbytes={len(raw)}")


def test_deterministic_second_run():
    run_main()
    first = ENTRY.read_bytes()
    run_main()
    assert ENTRY.read_bytes() == first
