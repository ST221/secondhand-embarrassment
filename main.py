"""One joke about a phone dying at 1% battery, written to entry.txt."""

import os
from pathlib import Path

MAX_CHARS = 140

JOKE = (
    "At 1% I texted my ex \"I miss you,\" and my phone saw \"Read,\" saw the "
    "typing dots, saw them stop, and died of secondhand embarrassment."
)


def problems(line: str) -> list[str]:
    """Lists what would disqualify the joke; empty means it may be entered."""
    found = []
    if not 1 <= len(line) <= MAX_CHARS:
        found.append(f"{len(line)} characters, limit {MAX_CHARS}")
    if line != " ".join(line.split()):
        found.append("more than one line, or stray white space")
    return found


def main() -> None:
    found = problems(JOKE)
    if found:
        raise SystemExit("joke refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
