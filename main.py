"""Write one short make.fun entry text to the output folder."""

import os
import sys
from pathlib import Path

TEXT = "This lives behind the plasters in the bathroom cabinet, forgotten for a month. Lavender 1.2, mandarin 2.0, blackcurrant 1.2, petitgrain 0.6, orange blossom 0.5, jasmine 0.5, musk 0.6, vanilla 0.5, cedar 0.5, ambergris 0.4 g, 32 g alcohol, patch test. Forgetting is the maceration."


def output_directory() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = Path(output_directory())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
