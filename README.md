# make-fun-kitchen-santal33

[![make.fun · u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![make.fun rank · u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/kristinwinfredgi705-ship-it/make-fun-kitchen-santal33/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![make.fun reward · u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/kristinwinfredgi705-ship-it/make-fun-kitchen-santal33/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)

Entry for the make.fun bounty "Kitchen Perfumery: The Inspired-by
Santal 33 Formula": one concise DIY perfume recipe for a home
perfumer, with top, heart and base notes in grams, a dilution ratio,
mixing and maceration steps, and a patch-test safety note, in 1000
characters or fewer. It is an original inspired-by blend built from
the public notes, not the proprietary formula.

Cedar Cream keeps sandalwood firmly in charge (Australian
sandalwood 2.30g of the 5.40g oils, over 42%), with Virginia
cedarwood for dry structure, cypriol for the papyrus-like smoky edge
and only a trace of rectified birch tar (0.05g) for leather, so it
seasons rather than turns medicinal; violet leaf is likewise a trace,
with violet accord, orris and cardamom for the green-powdery lift.
Iso E Super and ambroxan add quiet diffusion and woody-amber
longevity behind the naturals. One 30g bottle at 18% oils, macerated
28 days, with a one-line tweak for the next batch and an SDS / IFRA
Category 4 check before weighing.

> Cedar Cream — inspired by Santal 33's public notes, not its formula. 30g EDP: 18% oils (5.4g) + 24.6g perfumer's alcohol. Creamy sandalwood, cedar, papyrus smoke, leather.
> Top: bergamot FCF 0.30g, cardamom 0.20g, violet leaf absolute 0.05g.
> Heart: violet accord 0.20g, orris butter 0.15g, cypriol (papyrus-like) 0.30g, Iso E Super 0.40g.
> Base: Australian sandalwood 2.30g, Virginia cedarwood 0.70g, labdanum resinoid 0.20g, rectified birch tar 0.05g, ambroxan 0.10g, white musk accord 0.45g.
> Mix: gloves, 0.01g scale, tare bottle. Weigh base→heart→top, fresh pipette, swirl; rest 48h. Add alcohol in 3 pours, shake 1min, cap/label/date.
> Macerate 28 days cool/dark, shake q2-3d; blotter d7/14/28. Rest 48h, chill-filter if hazy, sprayer.
> Tweak: +0.10g cardamom=lift, +0.20g sandalwood=cream (-alcohol).
> Safety: check SDS/IFRA Cat.4 limits first—birch tar/violet leaf potent, never exceed. Patch-test elbow 24h; stop if burning/itching/redness. Flammable: keep from heat/eyes/children.

## Run

```sh
python3 main.py
```

Writes the recipe to `/output/entry.txt` (inside the 1000-character
gate, trailing newline included) and prints it, after checking the
gram totals per layer, the 18% dilution, the character limit, and
that every ingredient, the mixing order, the maceration time and the
patch-test note are present. The same text is in `entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` (or `OUTPUT_DIR`) to write elsewhere for a local
run.

Entered on [make.fun](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2).
