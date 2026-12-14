import os

ENTRY = """STUDIO LOCK — 6 slots, 1 catalog:
[PROMPT] Studio photo of {{PRODUCT:material+color+size}}, {{POSE:front 3/4, label to camera}}, on {{BG:seamless matte #F2F2F0 sweep}}, {{LIGHT:softbox upper-left 45°, fill card right, faint rear rim}}, {{CAMERA:eye-level, lens 85mm f/8, 75% frame, sharp}}, {{STYLE:e-commerce hero, true color, soft shadow}}.
LOCK: one product; exact proportions/logo/cap+seams; no props/hands/text/watermark. Negative: blur, warp, extras, gradient BG, glare on label; glass/metal: black cards, no reflections.
EXAMPLE: sage ceramic mug 350ml, handle right, #F2F2F0 sweep, softbox 45°+fill+rim, lens 85mm f/8 eye-level, 75% frame, true color, soft shadow.
SWAP only PRODUCT+POSE; never light/BG/camera. CHECK: label reads at thumbnail, whites neutral, unclipped."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
