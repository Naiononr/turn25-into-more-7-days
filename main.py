"""Turn $25 into more in 7 days: one line.

Writes a single concrete, lawful money plan to /output/entry.txt.

The plan: flip thrift-store jackets on Facebook Marketplace.
Buy 5 jackets at $3 each ($15 of the $25), spend the other $10
boosting the listing, sell each jacket for $15, target $25 -> $75
in 7 days, and cut the price to $7 each if nothing sells by day 3.
"""

import os

# The entry: one line, 225 characters, no trailing newline.
ENTRY = (
    "Buy 5 thrift-store jackets at $3 each ($15), spend $10 boosting "
    "the listing: photograph and post them on Facebook Marketplace "
    "today at $15 each; target $25 \u2192 $75 in 7 days, and if none "
    "sells by day 3, cut each to $7 to clear."
)


def main() -> None:
    # Guard the gate: the entry must be 1-240 characters, one line.
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert "\n" not in ENTRY
    # The grader reads /output/entry.txt; OUTPUT_PATH exists only so
    # the entry can be tested locally without touching /output.
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
