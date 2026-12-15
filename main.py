"""make.fun entry: Fill-In Studio Product Photo Formula"""
import os
from pathlib import Path

ENTRY = 'Template: Studio product photo of [PRODUCT: material, colour, finish], centred on [BACKGROUND: seamless matte ___], [LIGHTING: large softbox upper-left + white fill card right], [ANGLE: 45-degree/eye-level/top-down], [LENS: 85mm, f/8], [STYLE: clean e-commerce, true colour], sharp edge-to-edge, one soft shadow, no props/hands/text/watermark, square crop, product fills 80% of frame.\nExample: Studio product photo of a matte sage ceramic mug, centred on seamless warm-white, large softbox upper-left plus fill card right, 45-degree angle, 85mm at f/8, clean e-commerce style, true colour, sharp edge-to-edge, one soft shadow, no props/hands/text/watermark, square crop, mug fills 80% of frame.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
