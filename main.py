#!/usr/bin/env python3
"""The 100-Drop Mademoiselle - an original inspired-by DIY perfume recipe.

Final-round entry for make.fun's Coco Mademoiselle copycat recipe contest.
An original home blend built from the fragrance's public notes only
(Sicilian orange, bergamot / May rose, jasmine, lychee / patchouli,
vetiver, vanilla, white musk). It is not the commercial formula and
claims no connection to the house that makes the original.

Three candidate angles drafted in-session, and why two were rejected:

1. SOLID BALM TIN - beeswax + jojoba, scent folded in as it cools.
   Rejected: wax mutes the citrus opening that defines this fragrance,
   and judging a balm against sprays reads as dodging the brief.
2. TWO-BOTTLE LAYERING - a citrus top spray over a floral-base roller.
   Rejected: clever, but the brief asks for ONE short, simple recipe;
   two bottles, two routines and double the shopping reads as harder,
   and "easier to make" is an explicit judging criterion.
3. THE 100-DROP FORMULA (chosen) - exactly 100 drops of scent oils, so
   every drop is also 1% of the concentrate. A beginner can read the
   balance at a glance, halve it for a 10 ml bottle or double it for
   40 ml with no calculator, and check their own counting (the layers
   must add to 100 or a drop went astray). One bottle, one routine,
   kitchen equipment only - and the arithmetic is the original idea.
"""

# (layer, oil, drops) - drops double as percent of the scent concentrate.
FORMULA = [
    ("TOP - first 15 minutes", [
        ("Sweet orange essential oil (the Sicilian orange note)", 18),
        ("Bergamot essential oil, FCF / bergapten-free only", 14),
    ]),
    ("HEART - the next 2-3 hours", [
        ("Rose absolute (the May rose note)", 12),
        ("Jasmine absolute", 10),
        ("Lychee fragrance oil (skin-safe, cosmetic grade)", 10),
    ]),
    ("BASE - what is left on the wrist at bedtime", [
        ("Patchouli essential oil", 8),
        ("Vetiver essential oil", 4),
        ("Vanilla oleoresin (warm the bottle in your hand first)", 6),
        ("White musk fragrance oil (skin-safe, cosmetic grade)", 18),
    ]),
]

SHOPPING = [
    "the 9 oils listed below (small 5-10 ml bottles are plenty)",
    "perfumer's alcohol, or plain 96% ethanol / high-proof vodka",
    "one clean 20 ml glass spray bottle, one shot glass, one teaspoon",
    "a strip of masking tape and a pen for the label",
]

STEPS = [
    "Put the shot glass on the masking tape so drips show up. Add the "
    "BASE oils first, then the HEART, then the TOP - heaviest first, "
    "so the fleeting citrus spends the least time open to the air.",
    "Count out loud and tick each oil off on the tape. Your three "
    "layers must total 32 + 32 + 36 = 100 drops; if they do not, you "
    "miscounted, and it is far easier to fix now than after dilution.",
    "Swirl the shot glass for 10 seconds. It should smell too strong "
    "and a little muddy - that is normal at full strength.",
    "Pour it into the spray bottle (100 drops is about 4 ml), rinse "
    "the shot glass with a teaspoon of alcohol and add that too, then "
    "top up with alcohol to the 20 ml shoulder - about 16 ml in all, "
    "just over 3 teaspoons. That is roughly 20% parfum strength, so "
    "two or three sprays is a full wearing.",
    "Cap, shake 20 times, label with the date. Rest it in a dark "
    "cupboard 7 days, shaking once a day; sniff on day 1, 4 and 7 to "
    "watch the orange stop shouting and the rose step forward.",
    "Wear it on skin, not clothes: one spray per wrist, one at the "
    "neck. Do not rub wrists together - it crushes the top notes.",
]

TWEAKS = [
    "Too sweet? Next batch move 3 drops from white musk to bergamot.",
    "Too earthy? Halve the vetiver to 2 drops, give 2 to the orange.",
    "No lychee oil? Use 10 drops of a pear or white-tea fragrance oil; "
    "the fruit is there to make the rose sparkle, not to be tasted.",
    "Roller instead of spray? Halve every number (50 drops) in a "
    "10 ml roller, fill with fractionated coconut oil instead of "
    "alcohol; softer and closer to the skin.",
]

SAFETY = [
    "Bergamot MUST be FCF/bergapten-free - ordinary bergamot plus "
    "sunlight can burn and stain skin. This is the one non-negotiable.",
    "Patch-test on the inner elbow and wait 24 hours before wearing.",
    "Keep off broken skin, away from eyes, flames and children; the "
    "alcohol makes the finished spray flammable until it dries.",
]


def render():
    lines = []
    lines.append("THE 100-DROP MADEMOISELLE")
    lines.append("One 20 ml spray, mixed in a shot glass in about 10 minutes.")
    lines.append("An original inspired-by blend from the public notes -")
    lines.append("not the commercial formula, and not affiliated with it.")
    lines.append("")
    lines.append("THE IDEA: exactly 100 drops of scent oils, so each drop")
    lines.append("is 1% of the concentrate. Halve every number for a 10 ml")
    lines.append("bottle, double it for 40 ml - no calculator, ever.")
    lines.append("")
    lines.append("YOU NEED")
    for item in SHOPPING:
        lines.append(f"  - {item}")
    lines.append("")
    lines.append("THE 100 DROPS (drops = % of the scent concentrate)")
    for layer, oils in FORMULA:
        subtotal = sum(d for _, d in oils)
        lines.append(f"  {layer}  [{subtotal} drops]")
        for oil, drops in oils:
            lines.append(f"    {drops:>2} drops ({drops:>2}%)  {oil}")
    lines.append("  TOTAL: 100 drops = 100%")
    lines.append("")
    lines.append("MAKE IT")
    for i, step in enumerate(STEPS, 1):
        lines.append(f"  {i}. {step}")
    lines.append("")
    lines.append("TUNE THE NEXT BATCH (change one thing at a time)")
    for tweak in TWEAKS:
        lines.append(f"  - {tweak}")
    lines.append("")
    lines.append("SAFETY")
    for note in SAFETY:
        lines.append(f"  - {note}")
    lines.append("")
    lines.append("What you get: a bright orange-bergamot opening, a rosy")
    lines.append("jasmine heart with a lychee glint, settling into clean")
    lines.append("white musk over patchouli, vetiver and vanilla - the")
    lines.append("same journey as the original, mixed by your own hand.")
    return "\n".join(lines)


if __name__ == "__main__":
    print(render())
