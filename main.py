"""make.fun entry: From Last Night's Motivational Era"""
import os
from pathlib import Path

ENTRY = "You set me for 5 A.M. during last night's motivational era; I'm just the employee who has to deliver his decisions."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
