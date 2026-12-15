"""make.fun entry: Lock Pip: Character Consistency Formula"""
import os
from pathlib import Path

ENTRY = "LOCK PIP (original): 1) Reference sheet: front/3-4/profile, 6 expressions, poses, palette hex. Fixed anchors: round freckled face, copper bob + left star clip, teal overalls, cream tee, red sneakers, 3-head proportions. 2) Shot prompt: '[anchors verbatim], [action/expression], [set], [lens/camera move], [lighting], flat 2D storybook style; negative: extra fingers, hair/outfit change, text, watermark.' 3) Continuity: fixed seed + reference images (LoRA/adapter if supported, fixed weight); lock wardrobe/props/background; shot N end frame = N+1 start; one variable per retry. 4) Sound: one voice profile, fixed pitch/pace; dialogue first, time shots to lines, lip-sync to waveform; ambience bed, music -18dB under voice, SFX on beats. 5) QC/export: upscale 2x, 24fps interp, deflicker, inpaint warped hands/faces; H.264 1080x1920 or 16:9, -14 LUFS. 6) Fix: face drift=raise ref weight, lower motion; outfit swap=repeat anchors; flicker=lock seed+deflicker; bad sync=re-time to waveform."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
