"""Write the selected perfume recipe as deterministic UTF-8 text."""

import os
from pathlib import Path


ENTRY = "Lychee & Linen: original Coco Mademoiselle-inspired spray, 30 ml. Use Sicilian sweet orange and non-phototoxic bergamot (FCF) essential oils; other notes: skin-safe, alcohol-soluble fragrance oils. Respect each oil's leave-on limit. 1) In a medicine cup, count 40 drops: base: patchouli 6, vetiver 1, vanilla 2, white musk 3; heart: May rose 5, jasmine 3, lychee 7; top: Sicilian sweet orange 8, bergamot 5. 2) Add perfumer's alcohol to the 30 ml mark; stir with a teaspoon. 3) Funnel into a 30 ml spray bottle, cap and shake 30 seconds. 4) Rest 24 hours. Lychee adds a juicy glint to orange and rose; low vanilla keeps patchouli crisp. Patch-test before wearing; avoid eyes and keep from flame."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
