"""One bus, one excuse.

Writes the bus's single-sentence excuse to /output/entry.txt
for the make.fun bounty "Your Bus Drove Right Past Your Stop".
"""
import os

EXCUSE = (
    "I saw you waving, but Craig in seat four just unleashed a lukewarm "
    "egg salad, and my intake vents needed ten blocks of pure oxygen "
    "to keep from crying."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
