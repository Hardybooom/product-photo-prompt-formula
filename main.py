"""Entry program for make.fun bounty: The Product Photo Prompt Formula.

Writes the entry text to /output/entry.txt (the text the judge reads).
Run: python3 main.py
"""
from pathlib import Path

ENTRY = 'TEMPLATE: Studio e-commerce photo of [PRODUCT], [ANGLE: 45° hero / top-down / front eye-level], [LIGHTING: softbox left 45°, white bounce right, soft shadow beneath], [BACKGROUND: pure white #FFFFFF / warm beige studio sweep], [LENS: 85mm look, f/8, all sharp], [STYLE: clean catalog, true colors]. Centered, fills 85% of 1:1 frame, label readable. Negative: no hands, no text, no extra props, no glare on label.\nEXAMPLE: Studio e-commerce photo of a matte ceramic mug, 45° hero angle, softbox left 45°, white bounce right, soft shadow beneath, pure white #FFFFFF background, 85mm look at f/8, clean catalog, true colors. Mug centered, fills 85% of frame, logo readable. No hands, no text, no extra props.'


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output")
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
