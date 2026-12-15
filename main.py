"""make.fun entry: The Keys Were in the Coat"""
import os
from pathlib import Path

ENTRY = "I'm late because my house keys staged a protest and hid in the coat I was already wearing."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
