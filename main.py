"""It Works on My Machine: One Line Excuse.

Writes one line (<=200 chars) to /output/entry.txt: the excuse right after
"it works on my machine" -- specific (cache, undocumented env var), exact
hour (3 a.m.), exact person watching (the CEO at the demo).
"""
import os

LINE = (
    "It works on my machine \u2014 the cache expired at 3 a.m., "
    "the one env var nobody documented lives only on my laptop, "
    "and the CEO was watching the demo."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
