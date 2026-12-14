"""Produce the fixed Lychee & Linen artifact without external dependencies."""

from os import environ
from pathlib import Path


RECIPE_PARTS = (
    "Lychee & Linen, 30 ml: an original Coco Mademoiselle-inspired spray, lychee glinting over rose, mixed in 15 minutes, rested overnight.",
    "Need: 30 ml amber spray bottle, pipette, measuring glass, skin-fragrance perfumer's alcohol, oils labelled skin-safe/alcohol-soluble; obey each supplier's leave-on limit, lowering any note above it.",
    "1) Count 40 drops into the glass, base first: patchouli 6, vetiver 1, vanilla 2, white musk 3; heart: May rose 5, jasmine 3, lychee 7; top: Sicilian sweet orange 8, bergamot FCF 5.",
    "2) Add alcohol to the 30 ml mark, stir 10 seconds, funnel into bottle, cap, shake 30 seconds.",
    "3) Rest 24 hours, shake, spray a strip: lychee hiding rose? add 2 drops May rose; patchouli muddy? add 2 drops sweet orange.",
    "Patch-test before skin; keep from eyes/flame.",
)


def write_recipe(directory: Path) -> Path:
    """Join recipe segments with single spaces and append one LF byte.

    Writing encoded bytes preserves the artifact's whitespace on every platform.
    The returned path identifies the file inside the newly created destination.
    """
    payload = (" ".join(RECIPE_PARTS) + "\n").encode("utf-8")
    directory.mkdir(parents=True, exist_ok=True)
    artifact = directory / "entry.txt"
    artifact.write_bytes(payload)
    return artifact


if __name__ == "__main__":
    write_recipe(Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")))
