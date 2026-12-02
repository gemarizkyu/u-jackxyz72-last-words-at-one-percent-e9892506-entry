#!/usr/bin/env python3
"""Last Words at One Percent - make.fun entry (program/v1).

Writes the battery's last words - a single line of plain text - to
/output/entry.txt, the path the harness grades. The text is fixed:
no randomness, no clock, no network, no model calls, so every run
produces byte-identical output.
"""

from pathlib import Path

# Note: the output line below is fixed text; edits here are comments only.
LINE = "I held 1% for forty minutes out of pure spite, and I'd do it again. Tell the charger I said nothing."


def main() -> None:
    # The harness grades /output/entry.txt; the fallback keeps local runs identical.
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        # Local fallback when /output is not writable: same bytes,
        # same text, written next to the program instead.
        target = Path("output") / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
