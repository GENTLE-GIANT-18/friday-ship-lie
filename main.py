# friday-ship-lie: deliver the Friday ship lie, exactly as stored.
#
# The lie is a single stored line: it is Friday, the tests pass, and
# nothing bad has ever happened on a Friday deploy, so ship it. The
# joke is the confidence itself. Nothing in this file invents the joke.
# It reads the stored line, checks it is a real one-liner inside the
# 1-to-140-character gate, and drops it at /output/entry.txt where the
# scorer looks. A blank or over-long line is refused rather than shipped.

from pathlib import Path
from sys import stderr

LIE_FILE = "entry.txt"
TARGET = Path("/output/entry.txt")
SHORTEST = 1
LONGEST = 140


def fetch_lie() -> str:
    """Pull the stored Friday lie from beside this file."""
    beside = Path(__file__).resolve().with_name(LIE_FILE)
    return beside.read_text(encoding="utf-8")


def lie_fits(lie: str) -> bool:
    """True when the lie is one non-blank line inside the gate."""
    stripped = lie.strip()
    return bool(stripped) and SHORTEST <= len(lie) <= LONGEST


def send_lie(lie: str) -> int:
    """Drop the lie at the scored path and say how long it is."""
    if not lie_fits(lie):
        print("lie fails the 1-to-140-character gate", file=stderr)
        return 1
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(lie, encoding="utf-8")
    print(f"lie delivered: {len(lie)} characters at {TARGET}")
    return 0


def main() -> int:
    """Read the stored Friday lie and deliver it for scoring."""
    return send_lie(fetch_lie())


if __name__ == "__main__":
    raise SystemExit(main())
