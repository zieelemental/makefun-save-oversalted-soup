#!/usr/bin/env python3
"""Save the oversalted soup in 20 minutes.

Staged dilution with unsalted bulk, fat, and acid -- explicitly
skipping the potato-as-sponge myth -- with a reserved cup of broth
so overshooting the dilution can still be corrected before guests
sit down.
"""
import os

# The judge reads a single plain-text file; keep its name in one place.
OUTPUT_NAME = "entry.txt"
# Local runs without MAKEFUN_OUTPUT_DIR land here instead of /output.
FALLBACK_DIR = os.path.join(".", "output")

# Strategy: each step ends in a taste checkpoint, so the cook stops
# diluting as soon as balance returns instead of ending up with
# bland, watery soup. One text line per list element keeps the
# timed steps easy to scan while the pot is already on the stove.
ENTRY_LINES = [
    "Save the Oversalted Soup (guests in 20 minutes)",
    "",
    "1. Taste once. Skip potato-as-sponge tricks; they barely move salt.",
    "2. Reserve 1 cup broth. Add 2 cups unsalted water or stock, 1 diced carrot, 1 diced potato. Simmer 10 minutes.",
    "3. Stir in 1/2 cup cream or milk and 1 tsp lemon juice or vinegar. Simmer 2 minutes; taste.",
    "4. Still salty? Add 1 cup water and a handful of frozen peas or cooked rice; simmer 3 minutes.",
    "5. Rebalance with pepper, herbs, a pinch of sugar. Serve with plain bread; add reserved broth back only if you overshot.",
    "",
    "Why it works: dilution lowers salt concentration; unsalted bulk, fat and acid balance the rest - almost nothing wasted.",
]
ENTRY = "\n".join(ENTRY_LINES)


def output_path(out_dir: str) -> str:
    """Return the entry.txt path inside the given output directory."""
    return os.path.join(out_dir, OUTPUT_NAME)


def write_entry(out_dir: str) -> None:
    """Create out_dir if needed and write ENTRY with a trailing newline."""
    os.makedirs(out_dir, exist_ok=True)
    with open(output_path(out_dir), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


def main() -> None:
    """Write to MAKEFUN_OUTPUT_DIR, falling back to ./output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        write_entry(out_dir)
    except OSError:
        write_entry(FALLBACK_DIR)


# Deterministic entry point: same text on every run, no external input.
if __name__ == "__main__":
    main()
