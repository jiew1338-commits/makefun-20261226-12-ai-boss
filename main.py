#!/usr/bin/env python3
"""AI boss hiring line entry: publish the line as entry.txt."""
import os
from pathlib import Path

TEXT = "Hire me: I check my own work before calling it done, and when I fail, I bring the error log instead of an excuse."


def main() -> int:
    assert len(TEXT) <= 200
    out = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
