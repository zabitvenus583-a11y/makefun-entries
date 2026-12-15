"""make.fun entry: Fixed, Eventually, Almost Exactly"""
import os
from pathlib import Path

ENTRY = 'Good news: fixed! The tiny patch only took three days, 47 files and renaming the project, but the button now does almost exactly what it did before.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
