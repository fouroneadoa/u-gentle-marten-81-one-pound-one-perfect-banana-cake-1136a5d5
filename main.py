"""One Pound, One Perfect Banana Cake - Brown-Butter Loaf.

Writes the winning recipe (988 characters, inside the 1-1000 gate) to
entry.txt in the grader output directory.

Stdlib only. The output directory is never deleted or recreated: the
grader mounts it and only MAKEFUN_OUTPUT_DIR is guaranteed to be set,
so write there first and fall back to OUT_DIR.
"""

import os

RECIPE = (
    "ONE POUND BANANA CAKE - BROWN-BUTTER LOAF\n"
    "1 lb (454g) each of plain flour, unsalted butter, caster sugar, eggs (about 9) "
    "and very ripe bananas (about 4, black skins). Total 5 lb (2,270g).\n"
    "Oven 175C/350F. Butter a 23x13cm loaf tin, line the base.\n"
    "1. Brown butter 5 min till nutty; cool 10 min.\n"
    "2. Mash bananas + 1 tsp lemon juice till jammy.\n"
    "3. Beat butter + sugar 4 min till pale and fluffy.\n"
    "4. Add eggs one by one, then bananas.\n"
    "5. Fold flour in 2 goes, 10 strokes each.\n"
    "6. Bake 60-70 min; skewer out with moist crumbs, top springs back.\n"
    "Cool 15 min, then rack. Slice warm: tender golden crumb, caramel edges, deep banana perfume.\n"
    "Vary: fold in 100g dark chocolate chunks for a marbled crumb. Or swap half the sugar for brown sugar + 1 tsp cinnamon for toffee.\n"
    "Tips: Black bananas only - yellow ones taste flat; roast 10 min at 175C till black. "
    "Stop at the last streak - more mixing turns the crumb tough and tunnelled. "
    "Bake on the lowest shelf so it rises evenly, not domed and cracked."
)

MAX_CHARS = 1000


def output_dir():
    """Grader output dir: MAKEFUN_OUTPUT_DIR first, OUT_DIR as fallback."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    raise SystemExit("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set")


def main():
    if not 1 <= len(RECIPE) <= MAX_CHARS:
        raise SystemExit(f"recipe is {len(RECIPE)} chars, outside 1-{MAX_CHARS}")
    try:
        RECIPE.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"recipe is not valid UTF-8: {exc}")
    out = os.path.join(output_dir(), "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
