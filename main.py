"""make.fun entry: Three Percent, Done Pretending"""
import os
from pathlib import Path

ENTRY = "You ignored my 20% warning to lurk in a muted group chat, then filmed a sunset for people you don't like. 3%. We're done pretending."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
