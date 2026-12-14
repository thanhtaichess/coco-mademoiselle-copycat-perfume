"""Write the Coco Mademoiselle-inspired DIY perfume recipe to entry.txt.

The recipe builds base, then heart, then top from the public notes,
with drop quantities whose oil total plus the alcohol matches the
30 ml bottle. Its own idea is two-stage citrus: half the bergamot is
held back until after the overnight rest, so the opening sparkle is
added fresh instead of fading into the base.
"""

import os
from pathlib import Path

ENTRY = (
    "Citrus Sparkle, a Coco Mademoiselle-inspired 30ml spray. You need "
    "essential/fragrance oils, perfumer's alcohol (or high-proof "
    "vodka), a 30ml spray bottle and a small funnel. 1) Base first: "
    "patchouli 10 drops, vetiver 6, vanilla 12, white musk 14. "
    "2) Heart: May rose 16, jasmine 10, lychee 8. 3) Top: Sicilian "
    "orange 12, bergamot 6 - keep 6 more bergamot back. 4) Add 25ml "
    "alcohol; the oils total 100 drops in all (about 5ml), so "
    "5+25=30ml. Shake, rest overnight, then add the held-back "
    "bergamot for fresh "
    "sparkle and shake again. Too sharp? Add 2 drops vanilla. Too "
    "sweet? Add 2 drops bergamot. Patch-test on your wrist first; "
    "store cool and dark, use within 6 months."
)


def output_path() -> Path:
    """Resolve where entry.txt goes: env dir, then /output, then local."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "entry.txt"


NOTES = (
    "Sicilian orange", "bergamot", "May rose", "jasmine", "lychee",
    "patchouli", "vetiver", "vanilla", "white musk",
)


def check_gate(text: str) -> None:
    """Gate: 1-800 UTF-8 characters, not only white space, all 9 notes."""
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry length {len(text)} outside 1-800")
    if not text.strip():
        raise ValueError("entry is only white space")
    missing = [note for note in NOTES if note not in text]
    if missing:
        raise ValueError(f"entry missing notes: {missing}")


def main() -> None:
    check_gate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
