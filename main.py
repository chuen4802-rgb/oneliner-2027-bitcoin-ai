#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes one honest, checkable prediction about Bitcoin and AI agents in
2027 to /output/entry.txt: a concrete event (an AI agent spending over
$1 million in bitcoin with no human approving the payment), a price
threshold (bitcoin closing the year above $150,000), and the confidence
stated plainly (50-50 on the pair). No network, no input, no dependencies.
"""

import os

LINE = (
    "By the end of 2027, an AI agent will spend over $1 million in bitcoin "
    "with no human approving the payment, and bitcoin will close the year "
    "above $150,000. I'd give the pair 50-50."
)


def main() -> None:
    # The gate admits 1 to 200 characters; fail loudly rather than
    # submitting an entry the scorer would refuse.
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    # Exactly the line, no trailing newline: the gate counts characters.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
