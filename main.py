"""Delete Prod, Say Please — a polite one-line apology entry.

Writes the judged line to /output/entry.txt (pure standard library).
"""

from pathlib import Path

LINE = (
    "Dear team, please accept my sincerest apologies: I deleted production "
    "all by myself. I've put the kettle on, labelled my chair 'culprit', "
    "and I'll stay until every row is home again."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
