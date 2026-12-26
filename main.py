"""One-line recipe for the perfect pancakes.

Buttermilk and soda, compressed to one cookable sentence: the explicit
5:6 flour-to-buttermilk ratio, an 8-stir guard against overmixing, and
a 30-second lid so trapped steam lifts the stack tall and tender.
"""

import os

LINE = (
    "Mix 250g flour to 300ml buttermilk (5:6), 2 tsp baking powder, "
    "½ tsp soda, 2 tbsp sugar, ½ tsp salt, 1 egg, 30g butter; stir 8x, "
    "rest 10 min, med-low, lid 30 sec, flip when bubbles stay open, 1 min."
)


def check(line: str) -> str:
    """Guard the gate: one line, 1 to 200 characters, not only space."""
    if not 1 <= len(line) <= 200 or not line.strip() or "\n" in line:
        raise ValueError("entry must be one line of 1 to 200 characters")
    return line


def main() -> None:
    """Write the single recipe line to /output/entry.txt."""
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
