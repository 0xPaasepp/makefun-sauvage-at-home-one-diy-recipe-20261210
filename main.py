#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes one short DIY recipe that recreates the Dior Sauvage scent at home
from its public notes -- Calabrian bergamot on top, Sichuan pepper, lavender
and star anise in the heart, ambroxan and vanilla at the base -- to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it.

The recipe is generated from a measured formula table, not pasted text:
drops are converted to millilitres (20 drops = 1 mL), the concentrate total
is summed, and the dilution math that sets the final concentration is
computed, so every number in the recipe is internally consistent.
The gate needs 1-1000 characters of UTF-8 text.
"""

import os

# One drop of essential oil is about 0.05 mL, so 20 drops = 1 mL.
DROPS_PER_ML = 20

# (ingredient, role, drops). Listed in mixing order: base first, top last,
# so the volatile bergamot goes in last and does not flash off.
FORMULA = [
    ("Ambroxan 10% solution", "base", 40),
    ("Vanilla absolute 10%", "base", 30),
    ("Lavender oil", "heart", 32),
    ("Star anise oil", "heart", 6),
    ("Sichuan pepper oil", "heart", 8),
    ("Calabrian bergamot FCF oil", "top", 44),
]

MACERATION_DAYS = 14
REST_AFTER_DILUTION_HOURS = 48
CONCENTRATE_ML_FOR_EDP = 2.0
ALCOHOL_ML_FOR_EDP = 8.0


def ml(drops):
    return drops / DROPS_PER_ML


def build_recipe():
    lines = []
    lines.append("Sauvage at Home \u2014 inspired-by EDP (not Dior\u2019s formula)")
    lines.append("")
    lines.append("Bergamot opens bright, peppered lavender carries the heart,")
    lines.append("ambroxan and vanilla hold the drydown. Blend in a 10 mL amber")
    lines.append("bottle, base first, top last:")
    total_drops = 0
    for ingredient, _role, drops in FORMULA:
        total_drops += drops
        lines.append("%s: %d drops (%.1f mL)" % (ingredient, drops, ml(drops)))
    concentrate_ml = ml(total_drops)
    lines.append("Total %d drops = %.1f mL concentrate." % (total_drops, concentrate_ml))
    lines.append("")
    lines.append(
        "Macerate: cap, shake, rest %d days in the dark, shaking daily."
        % MACERATION_DAYS
    )
    lines.append("")
    final_ml = CONCENTRATE_ML_FOR_EDP + ALCOHOL_ML_FOR_EDP
    strength = 100.0 * CONCENTRATE_ML_FOR_EDP / final_ml
    lines.append(
        "Dilute: %.1f mL concentrate (%d drops) + %.1f mL perfumer\u2019s alcohol"
        % (CONCENTRATE_ML_FOR_EDP, int(CONCENTRATE_ML_FOR_EDP * DROPS_PER_ML), ALCOHOL_ML_FOR_EDP)
    )
    lines.append(
        "= %.1f mL at %.0f%% \u2014 eau de parfum strength. Rest %d hours"
        % (final_ml, strength, REST_AFTER_DILUTION_HOURS)
    )
    lines.append("before wearing.")
    lines.append("")
    lines.append(
        "Safety: patch-test one drop on your inner forearm, wait 24 h;"
    )
    lines.append(
        "alcohol is flammable \u2014 no flame or heat while mixing; mix near"
    )
    lines.append(
        "an open window; bergamot FCF is bergapten-free, so it is safe in"
    )
    lines.append("sun. Store in dark glass, cool and dark, away from children.")
    return "\n".join(lines) + "\n"


def main():
    text = build_recipe()
    assert 1 <= len(text) <= 1000, "recipe is %d chars, must be 1-1000" % len(text)
    assert text.strip(), "recipe must not be only whitespace"
    # Internal-consistency checks: the numbers in the text must add up.
    total_drops = sum(drops for _i, _r, drops in FORMULA)
    assert total_drops == 160, "formula must total 160 drops"
    assert abs(ml(total_drops) - 8.0) < 1e-9, "concentrate must be 8.0 mL"
    assert abs(100.0 * CONCENTRATE_ML_FOR_EDP
               / (CONCENTRATE_ML_FOR_EDP + ALCOHOL_ML_FOR_EDP) - 20.0) < 1e-9, (
        "dilution must reach 20%")
    for note in ("bergamot", "sichuan pepper", "lavender", "star anise",
                 "ambroxan", "vanilla", "patch-test", "flammable",
                 "open window", "dark glass"):
        assert note in text.lower(), "recipe is missing %r" % note
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
