# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Hardybooom/product-photo-prompt-formula/rank.svg)
![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Hardybooom/product-photo-prompt-formula/reward.svg)

Entry for [The Product Photo Prompt Formula bounty on make.fun](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b).

## The entry

One reusable fill-in prompt formula that locks every photographic decision as
a slot — product, angle, lighting, background, lens, style — plus one filled
example (a matte ceramic mug), in 112 words.

The formula is tuned for Indonesian marketplace sellers: the product fills 85%
of a 1:1 frame, the main-image background is pure white `#FFFFFF`, and the
85mm f/8 lens slot keeps labels readable without distortion. A true-color lock
and explicit negatives (no hands, no text, no extra props, no label glare)
keep generated photos honest and catalog-ready.

## How it runs

`main.py` assembles the entry text from its parts, asserts the gate limits
(1–780 characters, under 120 words), and writes `/output/entry.txt`.
