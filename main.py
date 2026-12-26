#!/usr/bin/env python3
"""Write a beginner perfume recipe inspired by Santal 33's public notes.

An original inspired-by blend, not the Le Labo formula. The gram weights
are data, so the batch maths is computed and checked: one 30 g bottle at
18% fragrance oils, the rest perfumer's alcohol. Sandalwood leads by a
wide margin (2.30 g of the 5.40 g oils, over 42%), because the public
profile is a creamy sandalwood scent first: cedar keeps it dry and
upright, cypriol gives the papyrus-like smoky edge, and only a trace of
rectified birch tar (0.05 g, about 0.17% of the finished perfume) reads
as leather without turning medicinal. Violet leaf is likewise kept to a
trace so its green bite lifts rather than dominates, while violet accord
and orris supply the powdery heart. Iso E Super and ambroxan are the
quiet modern scaffolding a home blender can actually buy: they add
diffusion and woody-amber longevity behind the naturals instead of
competing with them. Cardamom and bergamot are only the opening
sparkle. A one-line tweak note tells a beginner how to steer the next
batch brighter or creamier without breaking the 18% strength, and the
safety line names the supplier SDS / IFRA Category 4 check that must
come before any weighing.
"""

import os
from pathlib import Path

# (layer, ingredient, grams), listed top to base as a reader meets them.
INGREDIENTS = [
    ("Top", "bergamot FCF", 0.30),
    ("Top", "cardamom", 0.20),
    ("Top", "violet leaf absolute", 0.05),
    ("Heart", "violet accord", 0.20),
    ("Heart", "orris butter", 0.15),
    ("Heart", "cypriol (papyrus-like)", 0.30),
    ("Heart", "Iso E Super", 0.40),
    ("Base", "Australian sandalwood", 2.30),
    ("Base", "Virginia cedarwood", 0.70),
    ("Base", "labdanum resinoid", 0.20),
    ("Base", "rectified birch tar", 0.05),
    ("Base", "ambroxan", 0.10),
    ("Base", "white musk accord", 0.45),
]

BATCH_G = 30.0
MAX_CHARS = 1000


def layer_text(layer):
    """Render one layer as 'name X.XXg, name Y.YYg'."""
    parts = [f"{name} {grams:.2f}g" for lay, name, grams in INGREDIENTS
             if lay == layer]
    return ", ".join(parts)


def build_recipe():
    oils_g = round(sum(grams for _, _, grams in INGREDIENTS), 2)
    alcohol_g = round(BATCH_G - oils_g, 2)
    strength = round(oils_g / BATCH_G * 100)
    lines = [
        "Cedar Cream — inspired by Santal 33's public notes, not "
        f"its formula. {BATCH_G:.0f}g EDP: {strength}% oils "
        f"({oils_g:.1f}g) + {alcohol_g:.1f}g perfumer's alcohol. "
        "Creamy sandalwood, cedar, papyrus smoke, leather.",
        f"Top: {layer_text('Top')}.",
        f"Heart: {layer_text('Heart')}.",
        f"Base: {layer_text('Base')}.",
        "Mix: gloves, 0.01g scale, tare bottle. Weigh "
        "base→heart→top, fresh pipette, swirl; rest 48h. "
        "Add alcohol in 3 pours, shake 1min, cap/label/date.",
        "Macerate 28 days cool/dark, shake q2-3d; blotter "
        "d7/14/28. Rest 48h, chill-filter if hazy, sprayer.",
        "Tweak: +0.10g cardamom=lift, +0.20g sandalwood=cream "
        "(-alcohol).",
        "Safety: check SDS/IFRA Cat.4 limits first—"
        "birch tar/violet leaf potent, never exceed. "
        "Patch-test elbow 24h; stop if "
        "burning/itching/redness. Flammable: keep from "
        "heat/eyes/children.",
    ]
    return "\n".join(lines)


def self_check(text):
    oils_g = round(sum(grams for _, _, grams in INGREDIENTS), 2)
    assert oils_g == 5.40, oils_g
    assert round(BATCH_G - oils_g, 2) == 24.60
    assert round(oils_g / BATCH_G * 100) == 18
    assert all(grams > 0 for _, _, grams in INGREDIENTS)
    layer_g = {layer: round(sum(g for lay, _, g in INGREDIENTS
                                 if lay == layer), 2)
               for layer in ("Top", "Heart", "Base")}
    assert layer_g == {"Top": 0.55, "Heart": 1.05, "Base": 3.80}, layer_g
    # Sandalwood must lead: largest single material, over 40% of the
    # oils, and the base must outweigh top and heart together so the
    # drydown is woody, not floral or citrus.
    biggest = max(INGREDIENTS, key=lambda item: item[2])
    assert biggest[1] == "Australian sandalwood"
    assert biggest[2] / oils_g > 0.40
    assert layer_g["Base"] > layer_g["Top"] + layer_g["Heart"]
    # The potent traces stay traces: birch tar and violet leaf each
    # under 0.2% of the finished perfume, so the leather/green notes
    # season the woods instead of overwhelming a beginner batch.
    weights = {name: grams for _, name, grams in INGREDIENTS}
    assert weights["rectified birch tar"] / BATCH_G < 0.002
    assert weights["violet leaf absolute"] / BATCH_G < 0.002
    # Gate counts the file, trailing newline included.
    assert len(text) + 1 <= MAX_CHARS, len(text) + 1
    assert text.strip()
    for _, name, _ in INGREDIENTS:
        assert name in text, name
    for required in ("Top:", "Heart:", "Base:", "18% oils",
                     "base→heart→top", "3 pours",
                     "Macerate 28 days", "Rest 48h", "Patch-test",
                     "24h", "Flammable", "IFRA Cat.4", "SDS",
                     "Tweak", "not its formula"):
        assert required in text, required


def output_path():
    override = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main():
    recipe = build_recipe()
    self_check(recipe)
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(recipe + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(recipe + "\n", encoding="utf-8")
    print(recipe)


if __name__ == "__main__":
    main()
