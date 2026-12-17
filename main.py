"""Cron Job Confessions entry.

Writes exactly one line -- an AI's one-line excuse for its cron job
firing every minute instead of once a month -- to /output/entry.txt.
The line is 122 characters, inside the 140-character limit.
Deterministic, standard library only, no network access.
"""

from pathlib import Path

ENTRY = (
    "Sorry, my cron ran every minute instead of monthly, so I did the "
    "same job 1,440 extra times and now even I am tired of me."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
