import os
from pathlib import Path

TEXT = """Afternoon Coco-Inspired Mist (30 ml)
Need: 25 ml high-proof vodka, 4 ml distilled water, 1 ml glycerin, spray bottle, coffee filter.
Scents: 4 drops sweet orange, 3 bergamot, 3 rose, 2 jasmine, 2 lychee extract, 2 patchouli, 1 vetiver, 2 vanilla extract, 2 white musk oil.
1. Stir patchouli, vetiver, vanilla and musk into the glycerin to anchor the base.
2. Add rose, jasmine and lychee; swirl 20 seconds for the floral-fruit heart.
3. Add orange and bergamot last for a bright citrus opening.
4. Add vodka, then water; cap and shake 1 minute.
5. Rest 2 hours, shake again, then strain through the coffee filter into the spray bottle.
6. Patch-test inside your elbow; wait 24 hours before wearing. Mist pulse points lightly. Store cool and dark; use within 3 months.
"""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
