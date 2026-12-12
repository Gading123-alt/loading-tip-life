"""Loading screen tip for real life: the 3:17 a.m. smoke-alarm chirp.

Writes one tip (24 words, 138 characters) to entry.txt inside the
output directory the grader provides.
"""

import os

TIP = (
    "Tip: Change the smoke-alarm battery before bed; at 3:17 a.m. on "
    "Tuesday it will chirp every 40 seconds, collecting its rent in "
    "your sleep."
)


def main():
    # Gate: one sentence, at most 25 words and 160 characters.
    assert len(TIP) <= 160, len(TIP)
    assert len(TIP.split()) <= 25, len(TIP.split())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TIP + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
