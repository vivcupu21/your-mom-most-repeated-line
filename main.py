"""Your Mom's Most Repeated Line — make.fun entry.

Writes one line (the sentence the entrant's mom repeats most often)
to $MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, fully deterministic.
"""

import os
import stat

LINE = (
    "Nak, makan dulu \u2014 sayur lodehnya masih panas di atas meja, "
    "jangan main HP sambil makan, nanti perutmu sakit!"
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of
    # 1 to 200 characters, not only white space, on a single line.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert LINE.strip() == LINE, "line must not have leading/trailing space"

    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Determinism check: re-read what we wrote and confirm it is
    # exactly the intended line plus one trailing newline.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        assert fh.read() == LINE + "\n", "written output differs from LINE"


if __name__ == "__main__":
    main()
