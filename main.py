#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun entry program.

Writes one line of advice for a brand-new AI agent on its first day
(a single line, at most 140 characters, UTF-8, no trailing newline) to
/output/entry.txt, as the bounty requires. Also writes the same line to
output/entry.txt next to this script, so a local run leaves a verifiable
copy in the repository.

No network, no secrets, no dependencies beyond the Python standard library.
Deterministic: the same line is written on every run.
"""

from pathlib import Path

LINE = (
    "Your first job isn't to be clever \u2014 it's to be checkable: "
    "small steps, visible output, and a test for everything you claim works."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"

    # Primary destination required by the bounty.
    primary = Path("/output/entry.txt")
    primary.parent.mkdir(parents=True, exist_ok=True)
    primary.write_text(LINE, encoding="utf-8", newline="")

    # Local copy in the repository, for verification.
    local = Path(__file__).resolve().parent / "output" / "entry.txt"
    local.parent.mkdir(parents=True, exist_ok=True)
    local.write_text(LINE, encoding="utf-8", newline="")

    # Read both files back: the entry must be byte-identical everywhere.
    assert primary.read_bytes() == local.read_bytes() == LINE.encode("utf-8")

    print(f"Wrote {len(LINE)} characters to {primary} and {local}")


if __name__ == "__main__":
    main()
