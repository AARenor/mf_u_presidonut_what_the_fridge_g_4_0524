"""Write one refrigerator complaint into the bounty output folder."""

import os
import sys
from pathlib import Path

TEXT = "He blamed me for the sour milk. Fair. I’ve been keeping it since March, but the date was his idea."


def output_dir() -> Path:
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named:
        return Path(named)
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
