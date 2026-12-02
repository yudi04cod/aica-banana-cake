#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the complete recipe deterministically to /output/entry.txt.
Gate: UTF-8 text, 1-1000 characters, not only whitespace.
"""

RECIPE = (
    "ONE-POUND BANANA CAKE: moist, golden, full of banana.\n"
    "\n"
    "1 lb (454 g) each: plain flour; softened butter; caster sugar; eggs, "
    "8 large, beaten; very ripe bananas, 4, mashed. Plus 2 tsp baking "
    "powder, 1 tsp vanilla, pinch of salt.\n"
    "\n"
    "Heat oven 180C (160C fan/350F); grease and line a 9-in round tin. "
    "1 Cream butter and sugar 3 min until pale. 2 Beat in eggs gradually, "
    "then vanilla. 3 Fold in banana. 4 Sift in flour, baking powder and "
    "salt; fold until just combined. 5 Bake 50-60 min until golden and a "
    "skewer comes out clean. 6 Cool in tin 10 min, then on a rack.\n"
    "\n"
    "Variations: A Chocolate swirl: fold 100 g dark choc chips and 2 tbsp "
    "cocoa in with the flour. B Spiced crumble: rub 50 g brown sugar, "
    "50 g flour, 30 g butter and 1 tsp cinnamon to crumbs; scatter on top.\n"
    "\n"
    "Tips: 1 Moist crumb: stop when the flour just disappears; overmixing "
    "dries the cake. 2 Even rise: room-temp butter and eggs mix evenly, so "
    "it rises level, not domed. 3 Banana flavour: use nearly black "
    "bananas; pale ones bake bland."
)


def main() -> None:
    import os

    text = RECIPE
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
