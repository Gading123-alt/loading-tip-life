"""Loading-screen tip for real life: one sentence, written for the judge."""

import os

TIP = (
    "Tip: Never trust a quiet dishwasher—it is deliberately saving "
    "one fork, tines up on cold kitchen tile, for your left bare foot at 12:04 a.m."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TIP + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
