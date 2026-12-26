"""Backup reindeer naming line, final wording: one line to disk."""

import os

RETAINER_REINDEER_LINE = "Retainer—Santa's backup reindeer, billing six carrots an hour just to stay sober on Christmas Eve."
REINDEER_OUTPUT_FILE = "/output/entry.txt"


def deliver_reindeer_line() -> None:
    os.makedirs(os.path.dirname(REINDEER_OUTPUT_FILE), exist_ok=True)
    with open(REINDEER_OUTPUT_FILE, "w", encoding="utf-8") as reindeer_handle:
        reindeer_handle.write(RETAINER_REINDEER_LINE)


if __name__ == "__main__":
    deliver_reindeer_line()
