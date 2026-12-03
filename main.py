"""Deliver the 3 December 2026 front page to the grader's output folder.

The picture itself was finished during the build and travels with this
repository as entry.png. This little program only moves those exact bytes
somewhere the grader can see them, and nothing else. It needs no network,
no third-party package, and it always writes the same bytes, so the two
grader runs end up with identical files.
"""

import os
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"
PROBE_NAME = ".writable-check"
FALLBACK_DIRNAME = "output"


def _directory_accepts_writes(directory):
    """Return True only if we can really create a file in `directory`."""
    try:
        directory.mkdir(parents=True, exist_ok=True)
    except OSError:
        return False
    probe = directory / PROBE_NAME
    try:
        probe.write_bytes(b"ok")
        probe.unlink()
    except OSError:
        return False
    return True


def pick_out_dir(script_dir):
    """Choose where entry.png goes, honouring the grader's env var first.

    When MAKEFUN_OUTPUT_DIR names a directory we can write to, use it.
    Anything else — unset, empty, or read-only — falls back to an
    `output` folder sitting next to this script.
    """
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if wanted and _directory_accepts_writes(Path(wanted)):
        return Path(wanted)
    fallback = script_dir / FALLBACK_DIRNAME
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback


def deliver_image():
    """Copy entry.png byte-for-byte into the chosen output directory."""
    script_dir = Path(__file__).resolve().parent
    source = script_dir / SOURCE_NAME
    if not source.is_file():
        print(f"error: {SOURCE_NAME} is not next to main.py", file=sys.stderr)
        return 1
    target = pick_out_dir(script_dir) / SOURCE_NAME
    data = source.read_bytes()
    target.write_bytes(data)
    written_back = target.read_bytes()
    if written_back != data:
        print(f"error: {target} does not match the shipped image", file=sys.stderr)
        return 1
    print(f"delivered {target} ({len(data)} bytes, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(deliver_image())
