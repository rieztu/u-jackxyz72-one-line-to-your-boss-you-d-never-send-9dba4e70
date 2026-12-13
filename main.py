#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send — make.fun entry."""

import os
from pathlib import Path

LINE = (
    "I loved how my 11pm fix became your 'leadership call' in the "
    "morning standup — next time, could my name at least get a guest-list spot?"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
