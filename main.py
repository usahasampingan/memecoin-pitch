"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin pitch to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic: the
same text is written on every run.
"""

import os

ENTRY = (
    "FORGOT is the only memecoin nobody can sell \u2014 no one remembers "
    "the seed phrase, so sell pressure is zero, guaranteed by amnesia, "
    "not by code, forever."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
