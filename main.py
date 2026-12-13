"""Orange-Rose Dusk: an original inspired-by perfume recipe entry."""

import os
from pathlib import Path

LINES = (
    "ORANGE-ROSE DUSK (inspired-by, not the original) - 10 ml spray",
    "You need: a 10 ml spray bottle, funnel, 8 ml perfumer's alcohol",
    "(or high-proof vodka), and cosmetic-grade oils.",
    "Drops - base first: patchouli 2, vetiver 1, vanilla 3, white musk",
    "fragrance oil 3. Heart: rose 5, jasmine 4, lychee fragrance oil 2.",
    "Top: bergamot 6, sweet orange 6. Add oils to the bottle in that order,",
    "top up with the alcohol, cap, and roll gently - never shake hard.",
    "Rest it in a dark cupboard 7 days, rolling once a day; the citrus",
    "sparkle settles into the rose-jasmine heart over the warm, musky base.",
    "Spray once on a wrist or scarf. Patch-test first, keep off broken skin,",
    "away from flame, and out of strong sun for an hour after applying.",
    "Too sharp? Add 1 vanilla drop. Too sweet? Add 1 bergamot drop, rest a day.",
)


def render():
    return "\n".join(LINES) + "\n"


def main():
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
