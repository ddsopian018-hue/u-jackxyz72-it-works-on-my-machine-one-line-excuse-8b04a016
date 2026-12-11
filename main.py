"""It Works on My Machine: One Line Excuse.

Technique: the specific-confession stack — green tests, a stale March
cache and an undocumented env var, so the excuse names exactly what
differed instead of blaming generic bugs.
"""

import os

LINE = (
    "It works on my machine: tests green, cache from March, "
    "USE_OLD_DB=1 nobody documented — it just never met your CEO "
    "double-clicking Pay at 3 a.m."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
