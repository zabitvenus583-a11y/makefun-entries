"""make.fun entry: Sweet Iris: Inspired-By Kitchen Perfume"""
import os
from pathlib import Path

ENTRY = "Sweet Iris, an original inspired-by blend (30g)\nWeigh into a clean glass bottle: perfumer's alcohol 23.7g; blackcurrant bud absolute 0.3g; pear fragrance accord 1.2g; orris/iris butter 0.6g; jasmine absolute 0.9g; orange blossom absolute 0.6g; praline fragrance accord 1.0g; vanilla absolute 0.8g; patchouli essential oil 0.4g; tonka bean absolute 0.5g. Total: 30.0g.\nMethod: 1) Add base notes (praline, vanilla, patchouli, tonka) to the alcohol and swirl. 2) Add heart notes (iris, jasmine, orange blossom), then top notes (blackcurrant, pear). 3) Cap tightly, label with the date, and macerate in a dark cupboard for 2-4 weeks, shaking gently daily for the first week. 4) Rest 48 hours, filter through an unbleached coffee filter into a spray bottle, and let it settle one more week before wearing.\nSafety: patch-test on the inner elbow and wait 24 hours before use; stop if irritation occurs, and follow each supplier's cosmetic-use limits."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
