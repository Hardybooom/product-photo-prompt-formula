import os

TEMPLATE_PARTS = [
    "TEMPLATE: Studio e-commerce photo of [PRODUCT], ",
    "[ANGLE: 45° hero / top-down / front eye-level], ",
    "[LIGHTING: softbox left 45°, white bounce right, soft shadow beneath], ",
    "[BACKGROUND: pure white #FFFFFF / warm beige studio sweep], ",
    "[LENS: 85mm look, f/8, all sharp], ",
    "[STYLE: clean catalog, true colors]. ",
    "Centered, fills 85% of 1:1 frame, label readable. ",
    "Negative: no hands, no text, no extra props, no glare on label.",
]

EXAMPLE_PARTS = [
    "EXAMPLE: Studio e-commerce photo of a matte ceramic mug, ",
    "45° hero angle, softbox left 45°, white bounce right, ",
    "soft shadow beneath, pure white #FFFFFF background, ",
    "85mm look at f/8, clean catalog, true colors. ",
    "Mug centered, fills 85% of frame, logo readable. ",
    "No hands, no text, no extra props.",
]


def build_entry():
    template = "".join(TEMPLATE_PARTS)
    example = "".join(EXAMPLE_PARTS)
    entry = template + "\n" + example + "\n"
    # Gate guard: the sealed scorer accepts 1..780 chars and the brief caps
    # the formula at 120 words; fail loudly here instead of shipping invalid.
    assert 1 <= len(entry) <= 780, len(entry)
    assert len(entry.split()) < 120, len(entry.split())
    return entry


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry = build_entry()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)


main()
