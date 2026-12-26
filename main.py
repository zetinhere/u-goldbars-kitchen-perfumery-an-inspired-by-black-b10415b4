#!/usr/bin/env python3
"""Write one short inspired-by Black Opium DIY perfume recipe to /output/entry.txt."""

import os

RECIPE = """Midnight Roast (inspired by Black Opium) - 30.00g, 20% EDP
Weigh (0.01g scale):
Black coffee oil/CO2 1.80g
Vanilla oleoresin 1.50g
Jasmine sambac oil 0.60g
Orange blossom oil 0.45g
Pear fragrance oil 0.30g
Pink pepper oil 0.15g
Patchouli oil 0.60g
Cedarwood oil 0.60g
Perfumer's alcohol 24.00g
Coffee leads vanilla 6:5, unsweetened and bitter; vanilla only rounds the edges: dark gourmand, not cafe latte or dessert. Florals/pear lift; patchouli/cedar ground it. Pear/pepper sparkle, jasmine-coffee heart, vanilla-wood base.
Mix: 1) Patchouli, cedar, vanilla into amber glass; swirl. 2) Add jasmine, orange blossom, pear, pink pepper, then coffee last. 3) Cover; rest concentrate 48 hours. 4) Pour alcohol in slowly; shake 1 minute.
Macerate sealed, dark and cool 4 weeks: shake daily week 1, then weekly. Chill 2 hours, coffee-filter, cure 7 more days, spray-bottle. Use 1-2 sprays.
Patch test: 1 drop inside elbow, wait 24 hours; skip if red/itchy. Avoid eyes/broken skin. Flammable.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
