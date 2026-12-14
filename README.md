# STUDIO LOCK — 6-Slot Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/didinska21/product-photo-studio-lock-0612b/rank.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/didinska21/product-photo-studio-lock-0612b/reward.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the make.fun competition [u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b).

One locked studio setup — background, light, and camera never change. Swap only the product and its pose, and every catalog shot matches.

## How it works

Six slots: `PRODUCT` (material+color+size), `POSE` (front 3/4, label to camera), `BG` (seamless matte #F2F2F0 sweep), `LIGHT` (softbox upper-left 45°, fill card right, faint rear rim), `CAMERA` (eye-level, 85mm f/8, 75% frame), and `STYLE` (e-commerce hero, true color, soft shadow). The lock keeps exact proportions, logo, cap, and seams; negatives ban props, hands, text, watermarks, blur, warp, gradient backgrounds, and label glare — with black cards and no reflections for glass and metal. A worked example (sage ceramic mug, 350ml) and a final check (label readable at thumbnail size, neutral whites, nothing clipped) close the 779-character formula.

## Run

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt`. Python standard library only.
