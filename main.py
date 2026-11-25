"""Copy the generated entry image into the make.fun output directory."""

import os
import shutil
from pathlib import Path

ENTRY_SRC = Path(__file__).resolve().parent / "entry.png"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ENTRY_SRC, out_dir / "entry.png")


if __name__ == "__main__":
    main()
