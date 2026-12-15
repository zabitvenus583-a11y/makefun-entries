"""make.fun entry: The Bug Brought Friends"""
import os
from pathlib import Path

ENTRY = "I deployed on Friday so the bug could enjoy the weekend with everyone else — it brought friends, and now we're all on call."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
