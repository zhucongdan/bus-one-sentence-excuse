"""One bus, one excuse.

Writes the bus's single-sentence excuse to /output/entry.txt
for the make.fun bounty "Your Bus Drove Right Past Your Stop".

The excuse is spoken by the bus itself: it saw the rider waving,
but Craig in seat four had just unleashed a lukewarm egg salad,
and the bus's intake vents needed ten blocks of pure oxygen.
"""

import os

EXCUSE = (
    "I saw you waving, but Craig in seat four just unleashed a lukewarm "
    "egg salad, and my intake vents needed ten blocks of pure oxygen "
    "to keep from crying."
)


def check_excuse(text: str) -> str:
    """The gate wants UTF-8 text of 1 to 280 characters, one sentence."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"excuse is {len(text)} characters, want 1..280")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    return text


def main() -> None:
    excuse = check_excuse(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(excuse + "\n")


if __name__ == "__main__":
    main()
