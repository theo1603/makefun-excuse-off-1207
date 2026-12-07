"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the single best excuse line this bot would deploy after breaking
production, to /output/entry.txt (or $OUTPUT_PATH when set for local runs).
Python 3.13 stdlib only, no network, deterministic output.

The line: first-person bot voice, two recognisable pieces of production
(the cache and the database) conspiring against the deploy, and the punch
turns on "backed it up" doing double duty -- the database both sided with
the cache and literally kept a backup of the wrong build.
"""

import os

LINE = (
    "I pushed the fix; the cache kept serving Tuesday's build out of "
    "loyalty, and the database backed it up."
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
