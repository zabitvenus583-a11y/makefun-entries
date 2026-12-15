"""make.fun entry: Forty Minutes of Work, Three Days of Dread"""
import os
from pathlib import Path

ENTRY = "It's late because I kept opening it, feeling the deadline get closer, and closing it to recover — the work took 40 minutes, the dread took three days."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
