"""Write one exact Bitcoin price call for next Friday, with one reason.

Written on Sunday 13 December 2026 with BTC reclaiming $48,000 after
a $46,649 intraday low on 11 December, up about 10% on the week
while Fear & Greed sat at 7 (Extreme Fear). The line is a fixed,
deterministic string written to /output/entry.txt, the path the
competition harness reads, creating the directory first so the
program does not depend on the current working directory.
"""

from pathlib import Path

LINE = (
    "BTC closes Friday 18 December at $49,640: it reclaimed $48,000 "
    "while Fear & Greed sat at 7, so the next leg is short-covering "
    "through a thin $48.3K-$50K shelf, not fresh euphoria."
)


def check(line: str) -> str:
    """Fail loudly rather than emit anything but one line."""
    if not line.strip() or "\n" in line:
        raise ValueError("entry must be a single non-empty line")
    if "$49,640" not in line:
        raise ValueError("entry must carry the one exact number")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
