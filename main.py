"""Useless-invention pitch entry: write one fixed line to entry.txt.

The pitch itself lives in ``ENTRY`` below and is never computed at run
time, so every run produces the identical file. The writer targets the
directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``), writes
through a temporary file and renames it into place, then reads the result
back to prove the write landed. Standard library only; no network access,
no randomness, no input files.
"""

import os

ENTRY = "The AutoStir 3000 is a Bluetooth spoon that stirs your coffee 14% slower than your hand, requires a firmware update before breakfast, and cannot be switched off. Yours for $89."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write to a pid-tagged sibling temp file, then rename into place so a
    # reader never observes a half-written entry.
    tmp_name = ".entry.txt.tmp-%d" % os.getpid()
    tmp_path = os.path.join(out_dir, tmp_name)
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, path)
    # Prove the write landed: read the file back and require it to be
    # exactly ENTRY -- same text, valid UTF-8, non-empty, within the limit.
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    if text != ENTRY:
        raise SystemExit("entry.txt read-back mismatch")
    if not 1 <= len(text) <= 200:
        raise SystemExit("entry.txt length out of range")
    print(ENTRY)


if __name__ == "__main__":
    main()
