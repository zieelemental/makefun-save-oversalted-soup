#!/usr/bin/env python3
"""Write entry to /output/entry.txt (stdlib only, deterministic)."""
import os

ENTRY = 'Save the Oversalted Soup (guests in 20 minutes)\n\n1. Taste once. Skip potato-as-sponge tricks; they barely move salt.\n2. Reserve 1 cup broth. Add 2 cups unsalted water or stock, 1 diced carrot, 1 diced potato. Simmer 10 minutes.\n3. Stir in 1/2 cup cream or milk and 1 tsp lemon juice or vinegar. Simmer 2 minutes; taste.\n4. Still salty? Add 1 cup water and a handful of frozen peas or cooked rice; simmer 3 minutes.\n5. Rebalance with pepper, herbs, a pinch of sugar. Serve with plain bread; add reserved broth back only if you overshot.\n\nWhy it works: dilution lowers salt concentration; unsalted bulk, fat and acid balance the rest - almost nothing wasted.'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs(os.path.join(".", "output"), exist_ok=True)
        path = os.path.join(".", "output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
