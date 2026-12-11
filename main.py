"""Write this entry's single line of text for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "At 1% my phone dimmed the way my grandmother turns off the hall light while I'm still on the stairs."

assert 1 <= len(TEXT) <= 280


def main() -> None:
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
