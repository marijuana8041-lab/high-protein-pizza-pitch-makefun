"""make.fun entry: Pitch the 1 kg High-Protein Pizza.

Writes one short pitch for the 1 kg high-protein pizza recipe,
at most 600 characters, to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = "One kilo of dough, 90g of protein, zero guilt: this is a pizza that eats like a cheat meal and works like a meal plan. A crisp, high-protein crust piled with tomato, mozzarella, chicken and spinach \u2014 baked in 12 minutes, sliced into 8, gone in 5. No cauliflower pretending to be bread, no sad diet toppings: real dough, real cheese, real fuel. Make it once and your delivery app will file a missing-person report."

MAX_CHARS = 600


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
