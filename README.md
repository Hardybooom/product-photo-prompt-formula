# The Product Photo Prompt Formula

Entry for the make.fun bounty "The Product Photo Prompt Formula"
(https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b).

`main.py` writes one reusable fill-in AI image prompt formula (plus one filled
example) to `/output/entry.txt`. The formula locks every photographic decision
as a slot — angle, lighting, background, lens, style — so a seller only swaps
the product and one or two slot values.

Design choices from marketplace practice (Shopee / Tokopedia / TikTok Shop):

- Square 1:1 frame with the product filling 85% — the main-image norm on
  Indonesian marketplaces.
- Pure white `#FFFFFF` background option for main images, warm beige sweep
  for lifestyle slots.
- 85mm look at f/8: no wide-angle distortion on small products, whole product
  and label sharp.
- True-color lock and anti-glare / no-hands / no-text negatives: color drift
  and invented props are the top causes of buyer complaints and returns.

Run: `python3 main.py` → writes `/output/entry.txt` (705 characters,
112 words; gate is 780 characters / under 120 words).
